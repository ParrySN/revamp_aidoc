# service.py
from io import BytesIO
from PIL import Image
import base64
from model import ImageQualityModel

class ImageQualityService:
    """Service layer for image quality checking operations"""
    
    # Role-based messages for quality check
    ROLE_MESSAGES = {
        'patient': {
            'Standard': 'รูปชัดเจด พร้อมส่งประเมินเบื้องต้น',
            'Mis Orientation': 'รูปไม่ตรง กรุณาถ่ายใหม่ให้ตรงตามตำแหน่ง',
            'Non Standard': 'คุณภาพรูปไม่เพียงพอ กรุณาถ่ายใหม่',
            'Others': 'รูปไม่เหมาะสม กรุณาถ่ายใหม่'
        },
        'dentist': {
            'Standard': 'คุณภาพดีมาก สามารถใช้วินิจฉัยได้',
            'Mis Orientation': 'รูปภาพไม่ตรงตามมุมมาตรฐาน ควรถ่ายใหม่',
            'Non Standard': 'คุณภาพไม่ได้มาตรฐาน ไม่แนะนำให้ใช้วินิจฉัย',
            'Others': 'รูปภาพไม่เหมาะสม ไม่สามารถใช้ประเมินได้'
        },
    }
    
    @staticmethod
    def _prepare_image(image: Image.Image) -> Image.Image:
        """
        Convert image to RGB format
        
        Args:
            image: PIL Image object
            
        Returns:
            Image: RGB formatted image
        """
        # Convert RGBA to RGB if needed
        if image.mode in ('RGBA', 'LA') or (image.mode == 'P' and 'transparency' in image.info):
            image.load()
            alpha = Image.new("RGB", image.size, (255, 255, 255))
            alpha.paste(image, mask=image.split()[3] if len(image.split()) > 3 else None)
            image = alpha
        elif image.mode != 'RGB':
            image = image.convert('RGB')
        
        return image
    
    @staticmethod
    def check_quality_from_bytes(image_bytes: bytes) -> dict:
        """
        Check image quality from raw bytes
        
        Args:
            image_bytes: Raw image bytes
            
        Returns:
            dict: Prediction result with success status
        """
        try:
            # Open and prepare image
            image = Image.open(BytesIO(image_bytes))
            image = ImageQualityService._prepare_image(image)
            
            # Run prediction
            result = ImageQualityModel.predict(image, imgsz=256)
            
            return {
                "success": True,
                "class_id": result['class_id'],
                "class_name": result['class_name'],
                "confident": result['confidence']
            }
            
        except FileNotFoundError as e:
            return {
                "success": False,
                "error": f"Model file not found: {str(e)}"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to process image: {str(e)}"
            }
    
    @staticmethod
    def check_quality_from_base64(image_base64: str) -> dict:
        """
        Check image quality from base64 encoded string
        
        Args:
            image_base64: Base64 encoded image string
            
        Returns:
            dict: Prediction result with success status
        """
        try:
            # Decode base64
            image_bytes = base64.b64decode(image_base64)
            return ImageQualityService.check_quality_from_bytes(image_bytes)
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to decode base64 image: {str(e)}"
            }
    
    @staticmethod
    def get_role_message(class_name: str, role: str) -> str:
        """
        Get role-specific message based on quality class and user role
        
        Args:
            class_name: Quality class name ('Standard', 'Mis Orientation', etc.)
            role: User role ('patient', 'dentist', 'admin')
        
        Returns:
            str: Role-appropriate message
        """
        role = role.lower() if role else 'patient'
        
        # Default to patient if role not found
        if role not in ImageQualityService.ROLE_MESSAGES:
            role = 'patient'
        
        return ImageQualityService.ROLE_MESSAGES[role].get(
            class_name,
            ImageQualityService.ROLE_MESSAGES[role]['Others']
        )
    
    @staticmethod
    def get_classes() -> list:
        """
        Get available image quality classes
        
        Returns:
            list: List of class names
        """
        return ImageQualityModel.CLASSES
