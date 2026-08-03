"""
==========================================
Mushref System -- Password Reset Routes (Firebase)
==========================================
"""

from flask import Blueprint, request, jsonify
from config import db
from google.cloud.firestore_v1 import FieldFilter
import hashlib
import secrets
import uuid
import logging
import traceback
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash

logger = logging.getLogger(__name__)

password_reset_bp = Blueprint("password_reset", __name__)


def generate_otp(length=6):
    return ''.join([str(secrets.randbelow(10)) for _ in range(length)])

def hash_otp(otp):
    return hashlib.sha256(otp.encode('utf-8')).hexdigest()

def generate_reset_token():
    return str(uuid.uuid4())


def find_account_by_email(email):
    """Search users then students collections by email."""
    # Users (doctors/admins)
    docs = list(db.collection('doctors').where(filter=FieldFilter('email', '==', email)).limit(1).stream())
    if docs:
        u = docs[0].to_dict()
        return {
            "id": docs[0].id,
            "full_name": u.get('full_name', 'مستخدم'),
            "email": u.get('email', ''),
            "account_type": "user"
        }

    # Students
    docs = list(db.collection('students').where(filter=FieldFilter('email', '==', email)).limit(1).stream())
    if docs:
        s = docs[0].to_dict()
        return {
            "id": docs[0].id,
            "full_name": s.get('full_name', 'طالب'),
            "email": s.get('email', ''),
            "account_type": "student"
        }

    return None


def send_otp_email(email, otp, user_name):
    from config import Config
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    from email.header import Header

    subject = "Mushref -- Verification Code"
    body_html = f"""
    <div dir="rtl" style="font-family: Arial; max-width: 500px; padding: 30px; background: #0a0f1e; color: #f0f4ff; border-radius: 16px;">
        <h2 style="color: #22d3ee;">Mushref</h2>
        <p>Hello <strong>{user_name}</strong>,</p>
        <p>Your verification code:</p>
        <div style="font-size: 36px; font-weight: 900; letter-spacing: 8px; color: #22d3ee;">{otp}</div>
        <p style="color: #f87171;">Valid for 5 minutes only.</p>
    </div>
    """

    if not Config.EMAIL_HOST or not Config.EMAIL_USER:
        print(f"\n{'='*50}\n  OTP SIMULATION\n  To: {email}\n  OTP: {otp}\n{'='*50}\n")
        return True

    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'] = Header(subject, 'utf-8')
        msg['From'] = Config.EMAIL_USER
        msg['To'] = email
        msg.attach(MIMEText(body_html, 'html', 'utf-8'))
        server = smtplib.SMTP(Config.EMAIL_HOST, Config.EMAIL_PORT, timeout=15)
        server.starttls()
        server.login(Config.EMAIL_USER, Config.EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        logger.error(f"[OTP EMAIL ERROR] {e}")
        return False


def send_otp_sms(phone, otp, user_name):
    from config import Config
    if not getattr(Config, 'TWILIO_ACCOUNT_SID', None):
        print(f"\n  OTP SMS SIMULATION\n  To: {phone}\n  OTP: {otp}\n")
        return True
    try:
        from twilio.rest import Client
        client = Client(Config.TWILIO_ACCOUNT_SID, Config.TWILIO_AUTH_TOKEN)
        client.messages.create(
            body=f"Your Mushref code: {otp} — Valid 5 minutes.",
            from_=Config.TWILIO_PHONE_NUMBER, to=phone
        )
        return True
    except Exception as e:
        logger.error(f"[OTP SMS ERROR] {e}")
        return False


def send_otp_whatsapp(phone, otp, user_name):
    from config import Config
    if not getattr(Config, 'TWILIO_ACCOUNT_SID', None):
        print(f"\n  OTP WHATSAPP SIMULATION\n  To: {phone}\n  OTP: {otp}\n")
        return True
    try:
        from twilio.rest import Client
        client = Client(Config.TWILIO_ACCOUNT_SID, Config.TWILIO_AUTH_TOKEN)
        client.messages.create(
            body=f"Hello {user_name}, your Mushref code: *{otp}* — Valid 5 minutes.",
            from_=f"whatsapp:{Config.TWILIO_WHATSAPP_NUMBER}",
            to=f"whatsapp:{phone}"
        )
        return True
    except Exception as e:
        logger.error(f"[OTP WHATSAPP ERROR] {e}")
        return False


OTP_PROVIDERS = {'email': send_otp_email, 'sms': send_otp_sms, 'whatsapp': send_otp_whatsapp}


# ==========================================
# POST /auth/forgot-password
# ==========================================
@password_reset_bp.route("/forgot-password", methods=["POST"])
def forgot_password():
    try:
        data = request.get_json()
        email = data.get("email", "").strip()
        delivery_method = data.get("delivery_method", "email").strip().lower()
        phone = data.get("phone", "").strip()

        if not email:
            return jsonify({"success": False, "message": "Email is required"}), 400
        if delivery_method not in ('email', 'sms', 'whatsapp'):
            return jsonify({"success": False, "message": "Invalid delivery method"}), 400
        if delivery_method in ('sms', 'whatsapp') and not phone:
            return jsonify({"success": False, "message": "Phone number is required"}), 400

        account = find_account_by_email(email)
        if not account:
            return jsonify({"success": False, "message": "No account found with this email"}), 404

        # Rate limiting: max 3 requests per 15 minutes
        cutoff = (datetime.utcnow() - timedelta(minutes=15)).isoformat()
        recent_docs = list(
            db.collection('password_resets')
            .where(filter=FieldFilter('account_id', '==', account['id']))
            .where(filter=FieldFilter('created_at', '>=', cutoff))
            .stream()
        )
        if len(recent_docs) >= 3:
            return jsonify({"success": False, "message": "Too many requests. Try again in 15 minutes."}), 429

        # Generate & store OTP
        otp = generate_otp(6)
        expires_at = (datetime.utcnow() + timedelta(minutes=5)).isoformat()

        db.collection('password_resets').add({
            "account_id": account['id'],
            "account_type": account['account_type'],
            "otp_hash": hash_otp(otp),
            "delivery_method": delivery_method,
            "expires_at": expires_at,
            "created_at": datetime.utcnow().isoformat(),
            "used": False,
            "attempts": 0,
            "reset_token": None
        })

        # Send OTP
        provider = OTP_PROVIDERS.get(delivery_method)
        sent = provider(account["email"] if delivery_method == 'email' else phone, otp, account["full_name"])
        if not sent:
            return jsonify({"success": False, "message": "Failed to send verification code."}), 500

        method_names = {'email': 'Email', 'sms': 'SMS', 'whatsapp': 'WhatsApp'}
        return jsonify({
            "success": True,
            "message": f"Verification code sent via {method_names.get(delivery_method)}",
            "email": email
        }), 200

    except Exception as e:
        logger.error(f"[FORGOT PASSWORD ERROR] {str(e)}")
        traceback.print_exc()
        return jsonify({"success": False, "message": "Server error"}), 500


# ==========================================
# POST /auth/verify-otp
# ==========================================
@password_reset_bp.route("/verify-otp", methods=["POST"])
def verify_otp():
    try:
        data = request.get_json()
        email = data.get("email", "").strip()
        otp_input = data.get("otp", "").strip()

        if not email or not otp_input:
            return jsonify({"success": False, "message": "Email and OTP are required"}), 400

        account = find_account_by_email(email)
        if not account:
            return jsonify({"success": False, "message": "Account not found"}), 404

        now = datetime.utcnow().isoformat()

        # Find latest unused unexpired OTP
        resets = list(
            db.collection('password_resets')
            .where(filter=FieldFilter('account_id', '==', account['id']))
            .where(filter=FieldFilter('used', '==', False))
            .stream()
        )
        # Filter expired manually (Firestore string comparison works for ISO dates)
        valid_resets = [
            r for r in resets
            if r.to_dict().get('expires_at', '') > now
        ]
        if not valid_resets:
            return jsonify({"success": False, "message": "No valid verification code found. Request a new one."}), 404

        # Get the latest one
        latest = sorted(valid_resets, key=lambda r: r.to_dict().get('created_at', ''), reverse=True)[0]
        reset_data = latest.to_dict()
        reset_ref = latest.reference

        if reset_data.get('attempts', 0) >= 5:
            reset_ref.update({"used": True})
            return jsonify({"success": False, "message": "Max attempts exceeded. Request a new code."}), 429

        # Increment attempts
        reset_ref.update({"attempts": reset_data.get('attempts', 0) + 1})

        # Verify hash
        if hash_otp(otp_input) != reset_data.get('otp_hash'):
            remaining = 5 - (reset_data.get('attempts', 0) + 1)
            return jsonify({"success": False, "message": f"Invalid code. {remaining} attempt(s) remaining."}), 400

        # Generate reset token
        reset_token = generate_reset_token()
        reset_ref.update({"reset_token": reset_token})

        return jsonify({
            "success": True,
            "reset_token": reset_token,
            "message": "Verified successfully! You can now set a new password."
        }), 200

    except Exception as e:
        logger.error(f"[VERIFY OTP ERROR] {str(e)}")
        traceback.print_exc()
        return jsonify({"success": False, "message": "Server error"}), 500


# ==========================================
# POST /auth/reset-password
# ==========================================
@password_reset_bp.route("/reset-password", methods=["POST"])
def reset_password():
    try:
        data = request.get_json()
        reset_token = data.get("reset_token", "").strip()
        new_password = data.get("new_password", "").strip()

        if not reset_token or not new_password:
            return jsonify({"success": False, "message": "Missing data"}), 400
        if len(new_password) < 3:
            return jsonify({"success": False, "message": "Password must be at least 3 characters"}), 400

        # Find reset record by token
        docs = list(
            db.collection('password_resets')
            .where(filter=FieldFilter('reset_token', '==', reset_token))
            .where(filter=FieldFilter('used', '==', False))
            .stream()
        )
        if not docs:
            return jsonify({"success": False, "message": "Invalid or expired reset link"}), 404

        reset_doc = docs[0]
        reset_data = reset_doc.to_dict()

        # Check expiry (with 10 extra minutes grace)
        expires = reset_data.get('expires_at', '')
        grace = (datetime.utcnow() - timedelta(minutes=10)).isoformat()
        if expires < grace:
            return jsonify({"success": False, "message": "Invalid or expired reset link"}), 404

        account_id = reset_data.get('account_id')
        account_type = reset_data.get('account_type')
        hashed_pw = generate_password_hash(new_password)

        if account_type == 'user':
            db.collection('doctors').document(str(account_id)).update({"password_hash": hashed_pw})
        else:
            db.collection('students').document(str(account_id)).update({"password_hash": hashed_pw})

        # Invalidate token
        reset_doc.reference.update({"used": True})
        # Invalidate all other pending resets for this account
        all_resets = db.collection('password_resets')\
                       .where(filter=FieldFilter('account_id', '==', account_id))\
                       .where(filter=FieldFilter('used', '==', False)).stream()
        for r in all_resets:
            r.reference.update({"used": True})

        return jsonify({"success": True, "message": "Password changed successfully! You can now log in."}), 200

    except Exception as e:
        logger.error(f"[RESET PASSWORD ERROR] {str(e)}")
        traceback.print_exc()
        return jsonify({"success": False, "message": "Server error"}), 500
