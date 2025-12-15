from aidoc.domain.repositories.submission_repository import (
    get_paginated_submissions,
    get_filtered_submissions,
    get_submissions_summary,
    check_user_exists,
    get_submission_by_id
)


def get_submissions_list(page=1, per_page=10, status=None, patient_id=None):
    page = max(1, page)
    per_page = min(max(1, per_page), 100)
    
    # Check if user exists when patient_id is provided
    if patient_id and not check_user_exists(patient_id):
        raise ValueError("User not found")
    
    items, total = get_paginated_submissions(page, per_page, status, patient_id)
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "per_page": per_page,
        "total_pages": (total + per_page - 1) // per_page if total > 0 else 0
    }


def filter_submissions(page=1, per_page=10, ai_result=None, province=None, followup_status=None):
    page = max(1, page)
    per_page = min(max(1, per_page), 100)
    
    items, total = get_filtered_submissions(page, per_page, ai_result, province, followup_status)
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "per_page": per_page,
        "total_pages": (total + per_page - 1) // per_page if total > 0 else 0
    }


def get_summary():
    return get_submissions_summary()


def get_submission_detail(submission_id):
    submission = get_submission_by_id(submission_id)
    if not submission:
        raise ValueError("Submission not found")
    return submission

