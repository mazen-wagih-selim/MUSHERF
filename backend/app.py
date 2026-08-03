from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager
import os
import logging

from config import get_config
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.export import export_bp
from routes.gate import gate_bp
from routes.nfc import nfc_bp
from routes.password_reset import password_reset_bp
from routes.drive import drive_bp

# ==========================================
# Logging
# ==========================================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ==========================================
# Paths
# ==========================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, '..', 'frontend')


def create_app():
    # ✅ أهم تعديل هنا
    app = Flask(
        __name__,
        static_folder=os.path.join(FRONTEND_DIR, 'static'),
        static_url_path='/static'
    )

    @app.after_request
    def add_no_cache_headers(response):
        # Disable caching for JS and CSS files only
        if request.path.endswith(('.js', '.css')):
            response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
            response.headers['Pragma'] = 'no-cache'
            response.headers['Expires'] = '0'
        return response

    app.config.from_object(get_config())
    app.config['UPLOAD_FOLDER'] = os.path.join(FRONTEND_DIR, 'static', 'uploads')

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # CORS
    CORS(app, origins="*", supports_credentials=True)

    # JWT
    jwt = JWTManager(app)

    @jwt.unauthorized_loader
    def unauthorized(error):
        return jsonify({"success": False, "message": "يجب تسجيل الدخول"}), 401

    # Blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(password_reset_bp, url_prefix="/auth")
    app.register_blueprint(dashboard_bp, url_prefix="/dashboard")
    app.register_blueprint(drive_bp, url_prefix="/dashboard/drive")
    app.register_blueprint(export_bp, url_prefix="/export")
    app.register_blueprint(gate_bp, url_prefix="/gate")
    app.register_blueprint(nfc_bp, url_prefix="/nfc")

    # ==========================================
    # Uploads ONLY (سيب دي بس)
    # ==========================================
    @app.route('/static/uploads/<path:filename>')
    def serve_uploads(filename):
        return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

    # ==========================================
    # Frontend
    # ==========================================
    @app.route("/")
    def index():
        return send_from_directory(
            os.path.join(FRONTEND_DIR, 'templates'),
            "index.html"
        )

    @app.route("/health")
    def health():
        return jsonify({"status": "ok"})

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)