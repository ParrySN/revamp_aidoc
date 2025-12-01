# aidoc/domain/models/submission.py
from datetime import datetime
from aidoc.core.db import db

class Submission(db.Model):
    """Submission model with consent tracking for audit and compliance"""
    
    __tablename__ = 'submissions'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.String(100), nullable=True, index=True)
    lesion_image_path = db.Column(db.String(500), nullable=False)
    
    # Image quality
    image_quality_class_id = db.Column(db.Integer, nullable=True)
    image_quality_class_name = db.Column(db.String(100), nullable=True)
    image_quality_confidence = db.Column(db.Float, nullable=True)
    
    # CONSENT TRACKING (for audit and compliance)
    consent_given = db.Column(db.Boolean, nullable=False, default=False)
    consent_timestamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # Metadata
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    status = db.Column(db.String(50), default='pending')
    notes = db.Column(db.Text, nullable=True)
    
    def __repr__(self):
        return f'<Submission {self.id} - Consent: {self.consent_given}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'patient_id': self.patient_id,
            'lesion_image_path': self.lesion_image_path,
            'image_quality': {
                'class_id': self.image_quality_class_id,
                'class_name': self.image_quality_class_name,
                'confidence': self.image_quality_confidence
            },
            'consent_given': self.consent_given,
            'consent_timestamp': self.consent_timestamp.isoformat() if self.consent_timestamp else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'status': self.status,
            'notes': self.notes
        }
    
    def audit_log_entry(self):
        """Generate audit log for compliance"""
        return {
            'submission_id': self.id,
            'consent_given': self.consent_given,
            'consent_timestamp': self.consent_timestamp.isoformat() if self.consent_timestamp else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'patient_id': self.patient_id,
            'event': 'submission_created'
        }