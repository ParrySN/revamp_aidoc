# aidoc/api/v1/submission_api.py
from flask import Blueprint, request, jsonify
from aidoc.domain.services.submission_service import SubmissionService
import logging

logger = logging.getLogger(__name__)

bp = Blueprint('submission_api', __name__, url_prefix='/api/v1/submissions')


@bp.post('/')
def create_submission():
    """
    Create submission with CONSENT VALIDATION
    
    Required:
    - lesion_image: File
    - consent: Boolean (MUST be true)
    
    Returns 400 if consent missing or false
    Returns 201 if successful with audit log
    """
    try:
        if request.files:
            lesion_image = request.files.get('lesion_image')
            consent = request.form.get('consent')
            patient_id = request.form.get('patient_id')
            notes = request.form.get('notes')
        else:
            return jsonify({
                'success': False,
                'error': 'Invalid request format. Use multipart/form-data.'
            }), 400
        
        # Validate consent field present
        if consent is None:
            return jsonify({
                'success': False,
                'error': 'Consent field is required',
                'message': 'Submissions must include consent: true'
            }), 400
        
        # Validate image present
        if not lesion_image:
            return jsonify({
                'success': False,
                'error': 'lesion_image file is required'
            }), 400
        
        # Create submission
        result = SubmissionService.create_submission(
            lesion_image_file=lesion_image,
            consent=consent,
            patient_id=patient_id,
            check_image_quality=True,
            notes=notes
        )
        
        if result['success']:
            logger.info(f"Submission created via API: {result['submission']['id']}")
            return jsonify(result), 201
        else:
            error_msg = result.get('error', '')
            if 'consent' in error_msg.lower():
                return jsonify({
                    'success': False,
                    'error': error_msg,
                    'message': 'Consent is required and must be true'
                }), 400
            return jsonify(result), 400
            
    except Exception as e:
        logger.error(f"Error in create_submission: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@bp.get('/<int:submission_id>')
def get_submission(submission_id):
    """Get submission with consent info"""
    result = SubmissionService.get_submission(submission_id)
    return jsonify(result), 200 if result['success'] else 404


@bp.get('/audit/consent')
def get_consent_audit_log():
    """Get consent audit log for compliance"""
    try:
        from datetime import datetime
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        
        if start_date:
            start_date = datetime.fromisoformat(start_date)
        if end_date:
            end_date = datetime.fromisoformat(end_date)
        
        result = SubmissionService.get_consent_audit_log(start_date, end_date)
        return jsonify(result), 200 if result['success'] else 500
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400