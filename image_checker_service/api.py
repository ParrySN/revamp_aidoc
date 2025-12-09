# api.py
from fastapi import APIRouter, File, UploadFile, Form, HTTPException
from pydantic import BaseModel
from service import ImageQualityService

router = APIRouter()

class Base64ImageRequest(BaseModel):
    """Request model for base64 image input"""
    image_base64: str
    role: str = 'patient' 

class QualityResponse(BaseModel):
    """Response model for quality check results"""
    success: bool
    class_id: int = None
    class_name: str = None
    confident: float = None
    role_message: str = None
    error: str = None

class ClassesResponse(BaseModel):
    """Response model for available classes"""
    classes: list[str]

@router.get("/")
async def root():
    """Root endpoint with service information"""
    return {
        "service": "Image Quality Checker API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "classes": "/classes",
            "check_file": "/check",
            "check_base64": "/check/base64"
        }
    }

@router.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        # Verify model can be loaded
        from model import get_model
        get_model()
        return {"status": "healthy", "model_loaded": True}
    except Exception as e:
        return {"status": "unhealthy", "model_loaded": False, "error": str(e)}

@router.get("/classes", response_model=ClassesResponse)
async def get_classes():
    """Get available image quality classes"""
    return {"classes": ImageQualityService.get_classes()}

@router.post("/check", response_model=QualityResponse)
async def check_quality(image: UploadFile = File(...), role: str = Form('patient')):
    """
    Check image quality from uploaded file
    
    Args:
        image: Image file upload
        role: User role (patient/dentist) - optional, defaults to 'patient'
        
    Returns:
        QualityResponse: Prediction results with role-specific message
    """
    try:
        # Read image bytes
        image_bytes = await image.read()
        
        # Check quality
        result = ImageQualityService.check_quality_from_bytes(image_bytes)
        
        if not result["success"]:
            raise HTTPException(status_code=400, detail=result.get("error", "Unknown error"))
        
        # Add role-specific message
        result["role_message"] = ImageQualityService.get_role_message(
            result["class_name"], 
            role
        )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@router.post("/check/base64", response_model=QualityResponse)
async def check_quality_base64(request: Base64ImageRequest):
    """
    Check image quality from base64 encoded image
    
    Args:
        request: Request containing base64 encoded image and role
        
    Returns:
        QualityResponse: Prediction results with role-specific message
    """
    try:
        # Check quality
        result = ImageQualityService.check_quality_from_base64(request.image_base64)
        
        if not result["success"]:
            raise HTTPException(status_code=400, detail=result.get("error", "Unknown error"))
        
        # Add role-specific message
        result["role_message"] = ImageQualityService.get_role_message(
            result["class_name"], 
            request.role
        )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
