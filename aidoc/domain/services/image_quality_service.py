# aidoc/domain/services/image_quality_service.py
import base64
import requests

# แก้ URL ให้ตรงกับ service จริงของ Parry
IMAGE_QUALITY_API = "http://localhost:8000/check"


class ImageQualityService:
    @staticmethod
    def check_quality_from_file(image_file):
        """
        รับ werkzeug FileStorage จาก Flask (request.files['lesion_image'])
        ส่งไปยัง image_checker service แล้วคืน JSON
        """
        image_bytes = image_file.read()
        image_b64 = base64.b64encode(image_bytes).decode("utf-8")

        payload = {
            "image_base64": image_b64
        }

        try:
            resp = requests.post(IMAGE_QUALITY_API, json=payload, timeout=10)
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException as e:
            return {
                "success": False,
                "error": str(e)
            }
