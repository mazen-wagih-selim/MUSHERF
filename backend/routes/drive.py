"""
==========================================
Mushref System — Academic Drive Routes
==========================================
"""

from flask import Blueprint, jsonify, request, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from werkzeug.utils import secure_filename
from google.cloud.firestore_v1 import SERVER_TIMESTAMP, FieldFilter
from google.cloud import firestore
from config import db
import time
import os
import logging
from datetime import datetime

logger = logging.getLogger(__name__)
drive_bp = Blueprint("drive", __name__)

def _get_all_docs(collection, filters=None):
    ref = db.collection(collection)
    if filters:
        for field, op, value in filters:
            ref = ref.where(filter=FieldFilter(field, op, value))
    return [doc.to_dict() | {"_id": doc.id} for doc in ref.stream()]

def _create_notification(category, title, message, subject, doctor_id):
    db.collection('notifications').add({
        "type": "academic_drive",
        "category": category,
        "title": title,
        "message": message,
        "subject": subject,
        "doctor_id": doctor_id,
        "created_at": SERVER_TIMESTAMP,
        "read_by": []
    })

# ==========================================
# POST /dashboard/drive/upload (Materials)
# ==========================================
@drive_bp.route("/upload", methods=["POST"])
@jwt_required()
def upload_file():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("role") not in ("doctor", "admin"):
        return jsonify({"success": False, "message": "Unauthorized"}), 403

    subject_name = request.form.get("subject_name", "")
    title = request.form.get("title", "")
    description = request.form.get("description", "")
    category = request.form.get("category", "material")
    
    file = request.files.get("file")
    if not file or not file.filename:
        return jsonify({"success": False, "message": "No file provided"}), 400

    filename = secure_filename(file.filename)
    unique_name = f"drive_{int(time.time())}_{filename}"
    upload_dir = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, unique_name)
    file.save(file_path)
    file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
    file_size_str = f"{file_size_mb:.1f} MB"
    
    storage_url = f"/static/uploads/{unique_name}"
    file_type = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'other'

    doc_ref = db.collection('doctors').document(str(user_id)).get()
    doctor_name = doc_ref.to_dict().get("full_name", "") if doc_ref.exists else "Doctor"

    db.collection('drive_files').add({
        "doctor_id": str(user_id),
        "subject_name": subject_name,
        "title": title,
        "description": description,
        "file_type": file_type,
        "storage_url": storage_url,
        "file_size": file_size_str,
        "category": category,
        "upload_date": SERVER_TIMESTAMP,
        "uploaded_by_name": doctor_name
    })

    _create_notification(
        "file",
        "تم رفع ملف جديد",
        f"الدكتور {doctor_name} أضاف {title} في مادة {subject_name}",
        subject_name,
        str(user_id)
    )

    return jsonify({"success": True, "message": "File uploaded successfully"})

# ==========================================
# POST /dashboard/drive/video
# ==========================================
@drive_bp.route("/video", methods=["POST"])
@jwt_required()
def upload_video():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("role") not in ("doctor", "admin"):
        return jsonify({"success": False, "message": "Unauthorized"}), 403

    subject_name = request.form.get("subject_name", "")
    title = request.form.get("title", "")
    video_type = request.form.get("video_type", "youtube") # 'upload' | 'youtube'
    
    url = ""
    if video_type == "upload":
        file = request.files.get("file")
        if not file or not file.filename:
            return jsonify({"success": False, "message": "No video file provided"}), 400
        filename = secure_filename(file.filename)
        unique_name = f"video_{int(time.time())}_{filename}"
        upload_dir = current_app.config['UPLOAD_FOLDER']
        file.save(os.path.join(upload_dir, unique_name))
        url = f"/static/uploads/{unique_name}"
    else:
        url = request.form.get("url", "")

    doc_ref = db.collection('doctors').document(str(user_id)).get()
    doctor_name = doc_ref.to_dict().get("full_name", "") if doc_ref.exists else "Doctor"

    db.collection('drive_videos').add({
        "doctor_id": str(user_id),
        "subject_name": subject_name,
        "title": title,
        "video_type": video_type,
        "url": url,
        "thumbnail": "",
        "upload_date": SERVER_TIMESTAMP
    })

    _create_notification(
        "video",
        "تم رفع فيديو جديد",
        f"الدكتور {doctor_name} أضاف {title} في مادة {subject_name}",
        subject_name,
        str(user_id)
    )

    return jsonify({"success": True, "message": "Video added successfully"})

# ==========================================
# POST /dashboard/drive/exam
# ==========================================
@drive_bp.route("/exam", methods=["POST"])
@jwt_required()
def add_exam():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("role") not in ("doctor", "admin"):
        return jsonify({"success": False, "message": "Unauthorized"}), 403

    subject_name = request.form.get("subject_name", "")
    title = request.form.get("title", "")
    category = request.form.get("category", "exam") # امتحان / مراجعة / شيت / واجب
    due_date = request.form.get("due_date", "")

    file = request.files.get("file")
    storage_url = ""
    file_type = "other"
    file_size_str = "0 MB"
    if file and file.filename:
        filename = secure_filename(file.filename)
        unique_name = f"exam_{int(time.time())}_{filename}"
        upload_dir = current_app.config['UPLOAD_FOLDER']
        file_path = os.path.join(upload_dir, unique_name)
        file.save(file_path)
        storage_url = f"/static/uploads/{unique_name}"
        file_type = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'other'
        file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
        file_size_str = f"{file_size_mb:.1f} MB"

    doc_ref = db.collection('doctors').document(str(user_id)).get()
    doctor_name = doc_ref.to_dict().get("full_name", "") if doc_ref.exists else "Doctor"

    db.collection('drive_files').add({
        "doctor_id": str(user_id),
        "subject_name": subject_name,
        "title": title,
        "description": f"Due Date: {due_date}",
        "file_type": file_type,
        "storage_url": storage_url,
        "file_size": file_size_str,
        "category": category,
        "upload_date": SERVER_TIMESTAMP,
        "uploaded_by_name": doctor_name
    })

    _create_notification(
        "exam",
        "تم رفع امتحان/واجب جديد",
        f"الدكتور {doctor_name} أضاف {title} في مادة {subject_name}",
        subject_name,
        str(user_id)
    )

    return jsonify({"success": True, "message": "Exam added successfully"})

# ==========================================
# POST /dashboard/drive/announcement
# ==========================================
@drive_bp.route("/announcement", methods=["POST"])
@jwt_required()
def add_announcement():
    user_id = get_jwt_identity()
    claims = get_jwt()
    if claims.get("role") not in ("doctor", "admin"):
        return jsonify({"success": False, "message": "Unauthorized"}), 403

    data = request.get_json() if request.is_json else request.form
    subject_name = data.get("subject_name", "")
    title = data.get("title", "")
    body = data.get("body", "")
    priority = data.get("priority", "normal") # normal|important|urgent

    doc_ref = db.collection('doctors').document(str(user_id)).get()
    doctor_name = doc_ref.to_dict().get("full_name", "") if doc_ref.exists else "Doctor"

    db.collection('drive_announcements').add({
        "doctor_id": str(user_id),
        "subject_name": subject_name,
        "title": title,
        "body": body,
        "priority": priority,
        "created_at": SERVER_TIMESTAMP,
        "doctor_name": doctor_name
    })

    _create_notification(
        "announcement",
        "إعلان جديد",
        f"الدكتور {doctor_name} أضاف إعلان جديد في مادة {subject_name}",
        subject_name,
        str(user_id)
    )

    return jsonify({"success": True, "message": "Announcement added successfully"})

# ==========================================
# DELETE /dashboard/drive/<item_id>
# ==========================================
@drive_bp.route("/<item_id>", methods=["DELETE"])
@jwt_required()
def delete_item(item_id):
    claims = get_jwt()
    if claims.get("role") not in ("doctor", "admin"):
        return jsonify({"success": False, "message": "Unauthorized"}), 403
    
    deleted = False
    for coll in ['drive_files', 'drive_videos', 'drive_announcements']:
        doc_ref = db.collection(coll).document(item_id)
        if doc_ref.get().exists:
            doc_ref.delete()
            deleted = True
            break
            
    if deleted:
        return jsonify({"success": True, "message": "Item deleted successfully"})
    else:
        return jsonify({"success": False, "message": "Item not found"}), 404

# ==========================================
# GET Endpoints for Students/Doctors
# ==========================================
@drive_bp.route("/files", methods=["GET"])
@jwt_required()
def get_files():
    subject = request.args.get("subject")
    filters = [("subject_name", "==", subject)] if subject else None
    files = _get_all_docs('drive_files', filters)
    materials = [f for f in files if f.get('category') in ('material', 'pdf', 'ppt')]
    return jsonify({"success": True, "data": materials})

@drive_bp.route("/videos", methods=["GET"])
@jwt_required()
def get_videos():
    subject = request.args.get("subject")
    filters = [("subject_name", "==", subject)] if subject else None
    videos = _get_all_docs('drive_videos', filters)
    return jsonify({"success": True, "data": videos})

@drive_bp.route("/exams", methods=["GET"])
@jwt_required()
def get_exams():
    subject = request.args.get("subject")
    filters = [("subject_name", "==", subject)] if subject else None
    files = _get_all_docs('drive_files', filters)
    exams = [f for f in files if f.get('category') in ('exam', 'review', 'sheet', 'homework')]
    return jsonify({"success": True, "data": exams})

@drive_bp.route("/announcements", methods=["GET"])
@jwt_required()
def get_announcements():
    subject = request.args.get("subject")
    filters = [("subject_name", "==", subject)] if subject else None
    announcements = _get_all_docs('drive_announcements', filters)
    return jsonify({"success": True, "data": announcements})

@drive_bp.route("/notifications/unread", methods=["GET"])
@jwt_required()
def get_unread_notifications():
    user_id = get_jwt_identity()
    notifications = _get_all_docs('notifications', [("type", "==", "academic_drive")])
    unread = [n for n in notifications if str(user_id) not in n.get("read_by", [])]
    return jsonify({"success": True, "count": len(unread), "data": unread})

@drive_bp.route("/notifications/mark-read", methods=["POST"])
@jwt_required()
def mark_read():
    user_id = get_jwt_identity()
    notifications = _get_all_docs('notifications', [("type", "==", "academic_drive")])
    for n in notifications:
        if str(user_id) not in n.get("read_by", []):
            db.collection('notifications').document(n['_id']).update({
                "read_by": firestore.ArrayUnion([str(user_id)])
            })
    return jsonify({"success": True})
