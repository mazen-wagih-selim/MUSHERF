"""
==========================================
Mushref System — Configuration
==========================================
"""

import os
import firebase_admin
from firebase_admin import credentials, firestore
from datetime import timedelta


# =============================================
# Firebase Initialization
# =============================================
service_account = {
  "type": "service_account",
  "project_id": "musherf-e372a",
  "private_key_id": "9bdcdff9177cd2d08fb079226d7dde7723619a36",
  "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQChqPESe5Ejv2x5\nkawPBxTc9viaOA1tcTrBfn3iGvUVkhuPkYgZLgTkNivK6HfuSzhCD9jcN2wiv5Fb\nVkvi0ReWWvmnIdJIqPy28Vt8lR945rHmmHmRLJq/EvhqQeDM7XYp+ARhvBux9H8P\nH/lw/q7HLGW+b2gvWlTVkmnGw4QOr5x5fF8w13CZzLebygfmUOyo6RABKN/10ZpW\nj0gFAVEWZ7hqdFQoHpDtAV3VsJEe7ag8eplD4X2xRpGEylVGzAWLRuyfNcvkdD7/\nitRFtCWJwIsv57Py7ZyUKWQr6crvO79JYKJPosLzchZBgArDpSGTxh+nGyIxgf3K\nSpwoFlndAgMBAAECggEAASBzNefG70JRNeg3jb/48fUouE+KxeiVj/V5coP5MghJ\nDZZMWhRxBl8G7o3ThHDjluAMrCVrL7EntES8wUuc9pWmk1q8eiYSF3/UbsbfNK7r\nfqHWKXOy24EmPBZ7YCuAudt/x6Q0UadN+QD5BglRFEpcyPqMO09hSTq+4C5EZUpO\nbARm5DRmIP6AVfXv8udlTLtUhD9l4ERrj0pkyIh1IyCbrepsb4cyh677qTQOxpQo\nmReeoQ87s5d1pwKZzP9BDlDH/VZ/SXsviWcaGs+0nvB4f5dhVr/O2RhvDv1h1p2e\nvUcUrZw5ITxKpZGNlf7E7cMw61ibNFbVo+UnYUqcgwKBgQDVvsSdg1SlYN35Q3EQ\ntXU+G0Im1cSyLXCtOJ2iQoX+W2BRU95YFr6T+HWVB2yO11OjbT1dAU2TKJcb5lNI\nfLuvUWd2/aHBkxxAgkF+/2mKAoDDH0n5nO8hgnH001goaZL5Jh+OxcUnn3YESGua\nvupKKL8yF1dmDUlwzrPUXvut6wKBgQDBnj00nJZejZ5HWZh204dCoaVHwjcW6Wp/\nk4mymISxgq1My9HCTbyz53y69gsQtUF3S//Lwlzj1eu9jB+OnhwzIZ+NBtWbkC9J\nOYKVYQN/sPvFY7Mif95OQpFxe7lprpDZ+zGUc0Lmw1FYldxx+0AYu9QosymBmhNa\n5jyl3Mf9VwKBgGjf/WC7u6CZctCHAscMAcbDYSXk5Wn3Wb3kdZPTyCMReqTs3b+j\nCUdZNXg1+FHt3R/mzaEArqtx0xLhZCPA7+YJrxZ3RBLSt53/S1ugvov0xnD2vTk4\ngyyR8JAL0smhY3fT+M/4wc+7MhDP59w5qINSkt1lDoEIK+ypvxqIsDyZAoGBAJo+\n59+sB5cYF0ocNHwllBIfGL8MGDsmhPNRpFclbkDELC+MCHVU3Mot1o5TSQlsfNT/\nNK8tDjdryrxcjx9dEnYhiSwej7m4qhMZv9AlU1Y8trbP8HvBhmauXZQczt9EdJ1T\nonHzSQ7x9zItYUtkr/GEYUZzRNO83UKDPTmdo61NAoGAdMx+xaoE1pQudJQ9X4OD\n4dE7mijshfoGqC4B4U4oCjMLPCzl8jsTK1PQShE9jaID1qMW2ZW9tqDWDr6dNuVR\nigkuhMQkh7nuO3/tnxioMCFlpTw0I5DbGkyks4KdyG/2WNXXe/R0EOiaiuNDtkT2\nSwZasLA25hfihwML7Ys8wnc=\n-----END PRIVATE KEY-----\n",
  "client_email": "firebase-adminsdk-fbsvc@musherf-e372a.iam.gserviceaccount.com",
  "client_id": "101285955398058967152",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-fbsvc%40musherf-e372a.iam.gserviceaccount.com",
  "universe_domain": "googleapis.com"
}


if not firebase_admin._apps:
    cred = credentials.Certificate(service_account)
    firebase_admin.initialize_app(cred)

db = firestore.client()

class Config:
    # ------------------------------------------
    # Flask Core
    # ------------------------------------------
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'

    # ------------------------------------------
    # TEST_MODE
    # ------------------------------------------
    TEST_MODE = os.environ.get('TEST_MODE', 'false').lower() == 'true'

    # ------------------------------------------
    # Semester
    # ------------------------------------------
    SEMESTER_START_DATE = "2026-04-29"  # أول يوم في الفصل الدراسي

    # ------------------------------------------
    # JWT Authentication
    # ------------------------------------------
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-dev-secret-change-in-production'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)
    JWT_TOKEN_LOCATION = ["headers"]
    JWT_HEADER_NAME = "Authorization"
    JWT_HEADER_TYPE = "Bearer"

    # ------------------------------------------
    # CORS
    # ------------------------------------------
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*').split(',')
    CORS_SUPPORTS_CREDENTIALS = True

    # ------------------------------------------
    # Firebase (بدل MySQL)
    # ------------------------------------------
    FIREBASE_DB = db

    # ------------------------------------------
    # Email (SMTP)
    # ------------------------------------------
    EMAIL_HOST = os.environ.get('EMAIL_HOST', '')
    EMAIL_PORT = int(os.environ.get('EMAIL_PORT', 587))
    EMAIL_USER = os.environ.get('EMAIL_USER', '')
    EMAIL_PASSWORD = os.environ.get('EMAIL_PASSWORD', '')

    # ------------------------------------------
    # Twilio
    # ------------------------------------------
    TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID', '')
    TWILIO_AUTH_TOKEN = os.environ.get('TWILIO_AUTH_TOKEN', '')
    TWILIO_PHONE_NUMBER = os.environ.get('TWILIO_PHONE_NUMBER', '')
    TWILIO_WHATSAPP_NUMBER = os.environ.get('TWILIO_WHATSAPP_NUMBER', '')


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


config_by_name = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


def get_config():
    env = os.environ.get('FLASK_ENV', 'development')
    return config_by_name.get(env, DevelopmentConfig)
