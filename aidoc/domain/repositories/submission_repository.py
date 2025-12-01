# aidoc/domain/repositories/submission_repository.py
from datetime import datetime
from aidoc.core.db import db
from aidoc.domain.models.submission import Submission
import logging

logger = logging.getLogger(__name__)

class SubmissionRepository:
    
    @staticmethod
    def create_submission(lesion_image_path, consent_given, patient_id=None, 
                         image_quality_data=None, notes=None):
        """Create submission with consent validation"""
        if not consent_given:
            raise ValueError("Consent must be given to create a submission")
        
        if not lesion_image_path:
            raise ValueError("Lesion image path is required")
        
        submission = Submission(
            patient_id=patient_id,
            lesion_image_path=lesion_image_path,
            consent_given=consent_given,
            consent_timestamp=datetime.utcnow(),
            notes=notes,
            status='pending'
        )
        
        if image_quality_data:
            submission.image_quality_class_id = image_quality_data.get('class_id')
            submission.image_quality_class_name = image_quality_data.get('class_name')
            submission.image_quality_confidence = image_quality_data.get('confidence')
        
        try:
            db.session.add(submission)
            db.session.commit()
            logger.info(f"Submission created: {submission.audit_log_entry()}")
            return submission
        except Exception as e:
            db.session.rollback()
            logger.error(f"Error creating submission: {e}")
            raise
    
    @staticmethod
    def get_submission_by_id(submission_id):
        return Submission.query.get(submission_id)
    
    @staticmethod
    def get_all_submissions(limit=100, offset=0):
        return Submission.query.order_by(Submission.created_at.desc()).limit(limit).offset(offset).all()
    
    @staticmethod
    def get_consent_audit_log(start_date=None, end_date=None):
        """Get consent audit log for compliance"""
        query = Submission.query
        
        if start_date:
            query = query.filter(Submission.consent_timestamp >= start_date)
        if end_date:
            query = query.filter(Submission.consent_timestamp <= end_date)
        
        submissions = query.order_by(Submission.consent_timestamp.desc()).all()
        return [sub.audit_log_entry() for sub in submissions]