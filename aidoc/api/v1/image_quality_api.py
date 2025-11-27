# aidoc/api/v1/image_quality_api.py
from flask import Blueprint, request, jsonify
from aidoc.domain.services.image_quality_service import ImageQualityService

bp = Blueprint("image_quality_api", __name__, url_prefix="/api/v1/image-quality")

@bp.post("/check")
def check_quality():
    # 1. Try File Upload
    image_file = request.files.get("image")
    if image_file:
        result = ImageQualityService.check_quality_from_file(image_file)
        status_code = 200 if result["success"] else 400
        return jsonify(result), status_code
    
    # 2. Try Base64 JSON
    data = request.get_json(silent=True)
    if data and "image_base64" in data:
        result = ImageQualityService.check_quality_from_base64(data["image_base64"])
        status_code = 200 if result["success"] else 400
        return jsonify(result), status_code
    
    return jsonify({"success": False, "error": "No image uploaded"}), 400

@bp.get("/classes")
def get_classes():
    """Get available image quality classes"""
    return jsonify({"classes": ImageQualityService.CLASSES})    