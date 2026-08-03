from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from models.attendance import record_attendance

nfc_bp = Blueprint("nfc", __name__)

@nfc_bp.route("/scan", methods=["POST"])
@jwt_required()
def scan():
    claims = get_jwt()
    role = claims.get("role")

    if role not in ["admin", "doctor"]:
        return jsonify({"success": False, "message": "مش مسموح ليك"}), 403

    data = request.get_json()

    nfc_uid = data.get("nfc_uid")
    session_id = data.get("session_id")

    if not nfc_uid or not session_id:
        return jsonify({"success": False, "message": "بيانات ناقصة"}), 400

    result = record_attendance(nfc_uid, session_id)

    status_code = result.pop("http_status", 200 if result.get("success") else 409)
    return jsonify(result), status_code