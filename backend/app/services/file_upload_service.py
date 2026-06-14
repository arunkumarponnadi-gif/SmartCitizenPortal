import os
import uuid
from werkzeug.utils import secure_filename
from flask import current_app

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'pdf'}

class FileUploadService:
    @staticmethod
    def allowed_file(filename):
        return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

    @staticmethod
    def save_file(file) -> str:
        if not file or not file.filename:
            return None
            
        if not FileUploadService.allowed_file(file.filename):
            raise ValueError("File type not allowed")

        original_filename = secure_filename(file.filename)
        extension = original_filename.rsplit('.', 1)[1].lower() if '.' in original_filename else ''
        new_filename = f"{uuid.uuid4()}.{extension}"
        
        upload_folder = current_app.config['UPLOAD_FOLDER']
        # The app factory creates the folder relative to root_path's parent. 
        # But for simpler pathing, we can use an absolute path or relative to app root
        base_dir = os.path.abspath(os.path.join(current_app.root_path, '..'))
        full_upload_path = os.path.join(base_dir, upload_folder)
        
        os.makedirs(full_upload_path, exist_ok=True)
        
        file_path = os.path.join(full_upload_path, new_filename)
        file.save(file_path)
        
        # Return the relative path to be stored in DB
        return f"/{upload_folder}/{new_filename}"

file_upload_service = FileUploadService()
