from aidoc.core.db import get_db


def get_paginated_submissions(page=1, per_page=10, status=None, patient_id=None):
    offset = (page - 1) * per_page
    
    where_clauses = []
    params = []
    
    if status:
        where_clauses.append("sr.status = %s")
        params.append(status)
    
    if patient_id:
        where_clauses.append("sr.patient_id = %s")
        params.append(patient_id)
    
    where_sql = ""
    if where_clauses:
        where_sql = "WHERE " + " AND ".join(where_clauses)
    
    db, cursor = get_db()
    
    # Get total count
    cursor.execute(f"SELECT COUNT(*) as total FROM submission_record sr {where_sql}", params)
    total = cursor.fetchone()["total"]
    
    # Get paginated items with only necessary fields
    query = f"""
        SELECT 
            sr.id,
            sr.patient_id,
            sr.sender_id,
            sr.case_report,
            sr.fname,
            sr.location_province,
            sr.ai_prediction,
            sr.created_at,
            sr.channel,
            u.name as patient_name,
            u.surname as patient_surname,
            TIMESTAMPDIFF(YEAR, u.birthdate, CURDATE()) as patient_age
        FROM submission_record sr
        LEFT JOIN user u ON sr.patient_id = u.id AND u.is_patient = 1
        {where_sql}
        ORDER BY sr.created_at DESC
        LIMIT %s OFFSET %s
    """
    cursor.execute(query, params + [per_page, offset])
    items = cursor.fetchall()
    
    return items, total


def get_filtered_submissions(page=1, per_page=10, ai_result=None, province=None, followup_status=None):
    offset = (page - 1) * per_page
    
    where_clauses = []
    params = []
    
    if ai_result:
        where_clauses.append("sr.ai_prediction = %s")
        params.append(ai_result)
    
    if province:
        where_clauses.append("sr.location_province = %s")
        params.append(province)
    
    if followup_status:
        where_clauses.append("fr.followup_request_status = %s")
        params.append(followup_status)
    
    where_sql = ""
    if where_clauses:
        where_sql = "WHERE " + " AND ".join(where_clauses)
    
    db, cursor = get_db()
    
    # Get total count
    cursor.execute(f"""
        SELECT COUNT(*) as total 
        FROM submission_record sr
        LEFT JOIN followup_request fr ON sr.id = fr.submission_id
        {where_sql}
    """, params)
    total = cursor.fetchone()["total"]
    
    # Get paginated items with only necessary fields
    query = f"""
        SELECT 
            sr.id,
            sr.patient_id,
            sr.sender_id,
            sr.case_report,
            sr.fname,
            sr.location_province,
            sr.ai_prediction,
            sr.created_at,
            sr.channel,
            fr.followup_request_status,
            u.name as patient_name,
            u.surname as patient_surname,
            TIMESTAMPDIFF(YEAR, u.birthdate, CURDATE()) as patient_age
        FROM submission_record sr
        LEFT JOIN followup_request fr ON sr.id = fr.submission_id
        LEFT JOIN user u ON sr.patient_id = u.id AND u.is_patient = 1
        {where_sql}
        ORDER BY sr.created_at DESC
        LIMIT %s OFFSET %s
    """
    cursor.execute(query, params + [per_page, offset])
    items = cursor.fetchall()
    
    return items, total


def get_submissions_summary():
    db, cursor = get_db()
    
    # Get total count
    cursor.execute("SELECT COUNT(*) as total FROM submission_record")
    total = cursor.fetchone()["total"]
    
    # Get counts per AI prediction with labels
    cursor.execute("""
        SELECT 
            CASE 
                WHEN lesion_ai_version IS NULL OR lesion_ai_version = '1.0' THEN
                    CASE ai_prediction
                        WHEN '0' THEN 'ปกติ'
                        WHEN '1' THEN 'ก่อนมะเร็ง'
                        WHEN '2' THEN 'มะเร็ง'
                        ELSE ai_prediction
                    END
                WHEN lesion_ai_version = '2.0' THEN
                    CASE ai_prediction
                        WHEN '0' THEN 'ปกติ'
                        WHEN '1' THEN 'ก่อนมะเร็ง'
                        WHEN '2' THEN 'มะเร็ง'
                        ELSE ai_prediction
                    END
                ELSE ai_prediction
            END as prediction_label,
            COUNT(*) as count 
        FROM submission_record 
        GROUP BY prediction_label
    """)
    status_counts = {row["prediction_label"]: row["count"] for row in cursor.fetchall()}
    
    return {
        "total": total,
        "status_counts": status_counts
    }


def check_user_exists(user_id):
    db, cursor = get_db()
    cursor.execute("SELECT COUNT(*) as count FROM submission_record WHERE patient_id = %s", [user_id])
    result = cursor.fetchone()
    return result["count"] > 0


def get_submission_by_id(submission_id):
    db, cursor = get_db()
    
    query = """
        SELECT 
            sr.*,
            u.name as patient_name,
            u.surname as patient_surname,
            u.birthdate as patient_birthdate,
            u.sex as patient_sex,
            u.phone as patient_phone,
            u.national_id as patient_national_id,
            TIMESTAMPDIFF(YEAR, u.birthdate, CURDATE()) as patient_age,
            sender.name as sender_name,
            sender.surname as sender_surname,
            dentist.name as dentist_name,
            dentist.surname as dentist_surname
        FROM submission_record sr
        LEFT JOIN user u ON sr.patient_id = u.id AND u.is_patient = 1
        LEFT JOIN user sender ON sr.sender_id = sender.id
        LEFT JOIN user dentist ON sr.dentist_id = dentist.id AND dentist.is_specialist = 1
        WHERE sr.id = %s
    """
    
    cursor.execute(query, [submission_id])
    result = cursor.fetchone()
    
    return dict(result) if result else None

