# aidoc/domain/services/submission_service.py
from werkzeug.datastructures import FileStorage
from aidoc.domain.repositories.submission_repository import SubmissionRepository
from aidoc.domain.services.image_quality_service import ImageQualityService
from aidoc.utils.file_utils import save_uploaded_file
import logging

logger = logging.getLogger(__name__)

class SubmissionService:
    
    @staticmethod
    def validate_consent(consent_value):
        """Validate consent is provided and True"""
        if consent_value is None:
            raise ValueError("Consent field is required")
        
        # Handle string values from forms
        if isinstance(consent_value, str):
            consent_value = consent_value.lower() in ('true', '1', 'yes', 'on')
        
        if not consent_value:
            raise ValueError("Consent must be true to submit. User must agree to terms and conditions.")
        
        return True
    
    @staticmethod
    def create_submission(lesion_image_file, consent, patient_id=None, 
                         check_image_quality=True, notes=None):
        """Create submission with consent validation"""
        try:
            # STEP 1: Validate consent (CRITICAL)
            SubmissionService.validate_consent(consent)
            
            # STEP 2: Validate image file
            if not lesion_image_file or not isinstance(lesion_image_file, FileStorage):
                return {'success': False, 'error': 'Valid image file is required'}
            
            # STEP 3: Check image quality (optional - skip if service unavailable)
            image_quality_data = None
            if check_image_quality:
                try:
                    quality_result = ImageQualityService.check_quality_from_file(lesion_image_file)
                    
                    if quality_result.get('success'):
                        image_quality_data = {
                            'class_id': quality_result.get('class_id'),
                            'class_name': quality_result.get('class_name'),
                            'confidence': quality_result.get('confidence')
                        }
                    else:
                        # Log warning but continue without quality check
                        logger.warning(f"Image quality check failed: {quality_result.get('error')}")
                except Exception as e:
                    # Image quality service unavailable - log and continue
                    logger.warning(f"Image quality service unavailable: {e}")
            
            # STEP 4: Save image file
            lesion_image_file.seek(0)
            file_path = save_uploaded_file(lesion_image_file, folder='lesion_images')
            
            if not file_path:
                return {'success': False, 'error': 'Failed to save image file'}
            
            # STEP 5: Create submission with consent tracking
            submission = SubmissionRepository.create_submission(
                lesion_image_path=file_path,
                consent_given=True,
                patient_id=patient_id,
                image_quality_data=image_quality_data,
                notes=notes
            )
            
            logger.info(f"Submission created: ID {submission.id}, Consent: {submission.consent_timestamp}")
            
            return {
                'success': True,
                'message': 'Submission created successfully',
                'submission': submission.to_dict(),
                'audit_log': submission.audit_log_entry()
            }
            
        except ValueError as e:
            logger.warning(f"Validation error: {e}")
            return {'success': False, 'error': str(e)}
        except Exception as e:
            logger.error(f"Error creating submission: {e}")
            return {'success': False, 'error': f'Internal error: {str(e)}'}
    
    @staticmethod
    def get_submission(submission_id):
        try:
            submission = SubmissionRepository.get_submission_by_id(submission_id)
            if not submission:
                return {'success': False, 'error': 'Submission not found'}
            return {'success': True, 'submission': submission.to_dict()}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def get_consent_audit_log(start_date=None, end_date=None):
        try:
            audit_log = SubmissionRepository.get_consent_audit_log(start_date, end_date)
            return {'success': True, 'audit_log': audit_log, 'count': len(audit_log)}
        except Exception as e:
            return {'success': False, 'error': str(e)}