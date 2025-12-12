from datetime import datetime
from typing import Optional


class Submission:
    """Submission domain model"""
    
    def __init__(
        self,
        id: Optional[int] = None,
        patient_id: Optional[int] = None,
        lesion_image_path: Optional[str] = None,
        image_quality_class_id: Optional[int] = None,
        image_quality_class_name: Optional[str] = None,
        image_quality_confidence: Optional[float] = None,
        consent_status: Optional[str] = None,
        consent_timestamp: Optional[datetime] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
        status: Optional[str] = None,
        notes: Optional[str] = None,
    ):
        self.id = id
        self.patient_id = patient_id
        self.lesion_image_path = lesion_image_path
        self.image_quality_class_id = image_quality_class_id
        self.image_quality_class_name = image_quality_class_name
        self.image_quality_confidence = image_quality_confidence
        self.consent_status = consent_status
        self.consent_timestamp = consent_timestamp
        self.created_at = created_at
        self.updated_at = updated_at
        self.status = status
        self.notes = notes

    def to_dict(self):
        """Convert submission to dictionary"""
        return {
            "id": self.id,
            "patient_id": self.patient_id,
            "lesion_image_path": self.lesion_image_path,
            "image_quality_class_id": self.image_quality_class_id,
            "image_quality_class_name": self.image_quality_class_name,
            "image_quality_confidence": self.image_quality_confidence,
            "consent_status": self.consent_status,
            "consent_timestamp": self.consent_timestamp.isoformat() if self.consent_timestamp else None,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "status": self.status,
            "notes": self.notes,
        }
