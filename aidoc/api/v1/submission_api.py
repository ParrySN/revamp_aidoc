from flask import Blueprint, request, jsonify
from aidoc.domain.services.submission_service import (
    get_submissions_list,
    filter_submissions,
    get_summary,
    get_submission_detail
)

bp = Blueprint("submission_api", __name__, url_prefix="/api/v1/submissions")


@bp.get("/list")
def list_submissions():
    try:
        page = request.args.get("page", 1, type=int)
        per_page = request.args.get("per_page", 10, type=int)
        status = request.args.get("status", type=str)
        patient_id = request.args.get("patient_id", type=int)
        
        result = get_submissions_list(page, per_page, status, patient_id)
        return jsonify(result), 200
        
    except ValueError as e:
        return jsonify({"success": False, "error": str(e)}), 404
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@bp.get("/filter")
def filter_submissions_endpoint():
    try:
        page = request.args.get("page", 1, type=int)
        per_page = request.args.get("per_page", 10, type=int)
        ai_result = request.args.get("aiResult", type=str)
        province = request.args.get("province", type=str)
        followup_status = request.args.get("followupStatus", type=str)
        
        result = filter_submissions(page, per_page, ai_result, province, followup_status)
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@bp.get("/list/summary")
def list_summary():
    try:
        result = get_summary()
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@bp.get("/<int:submission_id>")
def get_submission(submission_id):
    try:
        result = get_submission_detail(submission_id)
        return jsonify(result), 200
        
    except ValueError as e:
        return jsonify({"success": False, "error": str(e)}), 404
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

