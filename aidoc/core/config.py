# aidoc/core/config.py
from urllib.parse import quote_plus

class Config:
    # import secrets; print(secrets.token_hex())
    SECRET_KEY = 'e3c527ed9640360190aea4b8438bf000351c648a46cfdaffa3a1dbfeda64db6d'
    
    # Database configuration for MySQL
    # To use ICOHOLD database, change to 'icohold.anamai.moph.go.th' or 'localhost'
    DB_HOST = 'localhost'
    DB_DATABASE = 'aidoc_development'
    # To use ICOHOLD database, change to 'patiwet' or 'root'
    DB_USER = 'root'
    # To use ICOHOLD database, change to 'icoh2017p@ssw0rd' or 'root'
    DB_PASSWORD = 'root'
    
    # URL-encode password to handle special characters like @ in password
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{quote_plus(DB_USER)}:{quote_plus(DB_PASSWORD)}@{DB_HOST}/{DB_DATABASE}?charset=utf8mb4"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_pre_ping': True,
        'pool_recycle': 3600,
    }
    
    # Versions
    AI_LESION_VER = '2.0'
    AI_QUALITY_VER = '1.3'
    WEB_VER = '3.0'
    CURRENT_AGREEMENT_VER = '0'
    CURRENT_CONSENT_VER = '0'
    
    # Maximum file size to be uploaded (15MB)
    MAX_CONTENT_LENGTH = 15 * 2**20
    
    # Upload settings
    UPLOAD_FOLDER = 'uploads'
    
    # Clear imageData/temp folder if #files in the temp folder is more than the threshold
    CLEAR_TEMP_THRESHOLD = 250