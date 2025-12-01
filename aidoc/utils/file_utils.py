# aidoc/utils/file_utils.py
import os
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
UPLOAD_BASE_DIR = 'uploads'

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_file(file, folder='images'):
    """Save uploaded file with unique filename"""
    if not file or not allowed_file(file.filename):
        return None
    
    upload_dir = os.path.join(UPLOAD_BASE_DIR, folder)
    date_dir = datetime.now().strftime('%Y/%m/%d')
    full_dir = os.path.join(upload_dir, date_dir)
    
    os.makedirs(full_dir, exist_ok=True)
    
    original_filename = secure_filename(file.filename)
    extension = original_filename.rsplit('.', 1)[1].lower()
    unique_filename = f"{uuid.uuid4().hex}.{extension}"
    
    file_path = os.path.join(full_dir, unique_filename)
    file.save(file_path)
    
    return file_path