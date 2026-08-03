from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash
from config import db
import logging
import traceback

logger = logging.getLogger(__name__)
auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    try:
        data = request.get_json()
        email = data.get("email", "").strip()
        password = data.get("password", "").strip()
        selected_role = data.get("role")

        if not email or not password:
            return jsonify({"success": False, "message": "البيانات غير مكتملة"}), 400

        user = None
        account_type = None

        if selected_role in ('doctor', 'admin'):
            # ← دور في doctors
            docs = db.collection('doctors').where(
                'email', '==', email).limit(1).stream()
            result = list(docs)
            if result:
                user = result[0].to_dict() | {"_doc_id": result[0].id}
                account_type = 'doctor'

        elif selected_role == 'student':
            docs = db.collection('students').where(
                'email', '==', email).limit(1).stream()
            result = list(docs)
            if result:
                user = result[0].to_dict() | {"_doc_id": result[0].id}
                account_type = 'student'

        else:
            # جرّب doctors الأول
            docs = db.collection('doctors').where(
                'email', '==', email).limit(1).stream()
            result = list(docs)
            if result:
                user = result[0].to_dict() | {"_doc_id": result[0].id}
                account_type = 'doctor'
            else:
                # جرّب students
                docs = db.collection('students').where(
                    'email', '==', email).limit(1).stream()
                result = list(docs)
                if result:
                    user = result[0].to_dict() | {"_doc_id": result[0].id}
                    account_type = 'student'

        if not user:
            return jsonify({"success": False, 
                          "message": "بيانات الاعتماد غير صحيحة"}), 401

        stored_password = user.get("password_hash") or user.get("password") or ""
        password_ok = False

        if stored_password.startswith("pbkdf2:") or stored_password.startswith("scrypt:"):
            password_ok = check_password_hash(stored_password, password)
        else:
            password_ok = (stored_password == password)

        if not password_ok:
            return jsonify({"success": False, 
                          "message": "بيانات الاعتماد غير صحيحة"}), 401

        actual_role = user.get("role", "student")

        if selected_role and actual_role != selected_role:
            role_ar = {'doctor': 'دكتور', 'admin': 'مدير', 'student': 'طالب'}
            return jsonify({
                "success": False,
                "message": f"هذا الحساب {role_ar.get(actual_role, actual_role)}"
            }), 403

        display_name = user.get("full_name") or user.get("username") or "مستخدم"
        user_id = user.get("_doc_id") or user.get("id") or ""

        token = create_access_token(
            identity=str(user_id),
            additional_claims={
                "role": actual_role,
                "name": display_name,
                "account_type": account_type
            }
        )

        return jsonify({
            "success": True,
            "token": token,
            "role": actual_role,
            "name": display_name,
            "photo_url": None
        }), 200

    except Exception as e:
        logger.error(f"[LOGIN ERROR] {str(e)}")
        traceback.print_exc()
        return jsonify({"success": False, "message": "حدث خطأ في الخادم"}), 500