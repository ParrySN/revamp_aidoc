# aidoc/api/v1/image_quality_api.py
from flask import Blueprint, request, jsonify
from aidoc.domain.services.image_quality_service import ImageQualityService

bp = Blueprint("image_quality_api", __name__, url_prefix="/api/v1/image-quality")


@bp.post("/check")
def check_quality():
    image_file = request.files.get("image")
    if not image_file:
        return jsonify({"success": False, "error": "No image uploaded"}), 400

    result = ImageQualityService.check_quality_from_file(image_file)
    return jsonify(result)
