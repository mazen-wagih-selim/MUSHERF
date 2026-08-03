"""
Flask Blueprint — Gate System (Firebase)
==============================
Endpoints:
  GET/POST /gate/scan?card_id=XXXXXXXX  — NodeMCU hardware endpoint (no JWT)
  GET      /gate/my-attendance           — Student's 14-week gate grid
  GET      /gate/check-today?student_id= — Returns {entered_today: bool}
  GET      /gate/violations?session_id=  — Live session violations
"""

import logging
from datetime import date, datetime

from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from google.cloud.firestore_v1 import FieldFilter

import time
import threading

# Caching for ultra-low latency & concurrency control
GATE_DEBOUNCE_CACHE = {}
gate_lock = threading.Lock()

from config import db
from utils.gate_helpers import (
    get_week_number,
    get_day_name,
    is_valid_entry,
    check_gate_today,
)

logger = logging.getLogger(__name__)

gate_bp = Blueprint("gate", __name__)

DAY_ORDER = ["السبت", "الأحد", "الاثنين", "الثلاثاء", "الأربعاء", "الخميس"]


# ── 1. GET/POST /gate/scan ────────────────────────────────────────────────────
@gate_bp.route("/scan", methods=["GET", "POST"])
def scan():
    card_id = request.args.get("card_id") or request.form.get("card_id")
    if not card_id:
        return jsonify({"status": "error", "open_gate": False, "message": "no_card_id"}), 400

    now_ts = time.time()
    
    # Ultra-low latency debounce (Anti-spam / Concurrency)
    with gate_lock:
        last_scan = GATE_DEBOUNCE_CACHE.get(card_id, 0)
        if now_ts - last_scan < 3.0: # 3 seconds debounce
            return jsonify({"status": "error", "open_gate": False, "message": "too_fast_spam"}), 429
        GATE_DEBOUNCE_CACHE[card_id] = now_ts

    today = date.today()
    valid, reason = is_valid_entry(today)
    if not valid:
        return jsonify({"status": "error", "open_gate": False, "message": reason})

    week_number = get_week_number(today)
    day_name    = get_day_name(today)
    today_str   = today.isoformat()

    try:
        # Find student by card_id
        docs = list(
            db.collection('students')
              .where(filter=FieldFilter('nfc_card_id', '==', card_id))
              .limit(1).stream()
        )

        if not docs:
            # Unknown card — log and deny
            db.collection('gate_attendance').add({
                "card_id": card_id,
                "week_number": week_number,
                "day_name": day_name,
                "entry_date": today_str,
                "status": "invalid",
                "entry_time": datetime.utcnow().isoformat()
            })
            logger.warning(f"[GATE] Unknown card scanned: {card_id}")
            return jsonify({"status": "error", "open_gate": False, "message": "unknown_card"})

        student_doc  = docs[0]
        student      = student_doc.to_dict()
        student_id   = student_doc.id
        student_name = student.get("full_name", "")

        # Check duplicate scan today
        existing = list(
            db.collection('gate_attendance')
              .where(filter=FieldFilter('student_id', '==', student_id))
              .where(filter=FieldFilter('entry_date', '==', today_str))
              .where(filter=FieldFilter('status', '==', 'valid'))
              .limit(1).stream()
        )
        if existing:
            logger.info(f"[GATE] Duplicate scan ignored for {student_name}")
            return jsonify({
                "status": "ok",
                "open_gate": True,
                "message": "already_recorded",
                "student_name": student_name,
                "week": week_number,
                "day": day_name,
            })

        # First scan — record entry
        db.collection('gate_attendance').add({
            "card_id": card_id,
            "student_id": student_id,
            "student_name": student_name,
            "week_number": week_number,
            "day_name": day_name,
            "entry_date": today_str,
            "status": "valid",
            "entry_time": datetime.utcnow().isoformat()
        })
        logger.info(f"[GATE] Entry recorded: {student_name} | W{week_number} {day_name}")
        return jsonify({
            "status": "ok",
            "open_gate": True,
            "message": "recorded",
            "student_name": student_name,
            "week": week_number,
            "day": day_name,
        })

    except Exception as e:
        logger.error(f"[GATE ERROR] scan: {e}")
        return jsonify({"status": "error", "open_gate": False, "message": "server_error"}), 500


# ── 2. GET /gate/my-attendance ────────────────────────────────────────────────
@gate_bp.route("/my-attendance", methods=["GET"])
@jwt_required()
def my_attendance():
    student_id = get_jwt_identity()

    try:
        att_docs = db.collection('gate_attendance')\
                     .where(filter=FieldFilter('student_id', '==', str(student_id)))\
                     .where(filter=FieldFilter('status', '==', 'valid'))\
                     .stream()

        present = set()
        for doc in att_docs:
            d = doc.to_dict()
            present.add((d.get('week_number'), d.get('day_name')))

        weeks = [
            {
                "week_number": w,
                "days": {day: ((w, day) in present) for day in DAY_ORDER},
            }
            for w in range(1, 15)
        ]

        student_doc = db.collection('students').document(str(student_id)).get()
        student_name = student_doc.to_dict().get('full_name', '') if student_doc.exists else ''

    except Exception as e:
        logger.error(f"[GATE ERROR] my_attendance: {e}")
        return jsonify({"error": "server_error"}), 500

    return jsonify({"student_name": student_name, "weeks": weeks})


# ── 3. GET /gate/check-today ──────────────────────────────────────────────────
@gate_bp.route("/check-today", methods=["GET"])
@jwt_required()
def check_today():
    student_id = request.args.get("student_id", "")
    if not student_id:
        # Fall back to JWT identity
        student_id = get_jwt_identity()

    try:
        entered = check_gate_today(str(student_id))
    except Exception as e:
        logger.error(f"[GATE ERROR] check_today: {e}")
        return jsonify({"error": "server_error"}), 500

    return jsonify({"entered_today": entered})


# ── 4. GET /gate/violations ───────────────────────────────────────────────────
@gate_bp.route("/violations", methods=["GET"])
@jwt_required()
def get_violations():
    session_id = request.args.get("session_id", "")
    if not session_id:
        return jsonify({"error": "missing session_id"}), 400

    try:
        docs = db.collection('gate_violations')\
                 .where(filter=FieldFilter('session_id', '==', str(session_id)))\
                 .stream()

        violations = []
        for doc in docs:
            d = doc.to_dict()
            attempt_time = d.get('attempt_time', '')
            # Format to HH:MM if ISO string
            if len(attempt_time) >= 16:
                attempt_time = attempt_time[11:16]
            violations.append({
                "student_id":   d.get('student_id'),
                "student_name": d.get('student_name'),
                "attempt_time": attempt_time
            })

        violations.sort(key=lambda x: x['attempt_time'], reverse=True)
        return jsonify(violations)

    except Exception as e:
        logger.error(f"[GATE ERROR] get_violations: {e}")
        return jsonify({"error": "server_error"}), 500
