# aidoc/frontend/submission_web.py
from flask import Blueprint, render_template, request, redirect, url_for, flash
from aidoc.domain.services.submission_service import SubmissionService

bp = Blueprint("submission_web", __name__, url_prefix="/submission")


@bp.get("/upload")
def upload_form():
    return render_template("pages/submission_form.html", active_page="submission")


@bp.post("/upload")
def upload_submit():
    try:
        lesion_image = request.files.get("lesion_image")
        consent = request.form.get("consent")
        patient_id = request.form.get("patient_id")
        notes = request.form.get("notes")
        
        # Validate consent
        if not consent:
            flash("คุณต้องยอมรับข้อกำหนดและเงื่อนไขก่อนส่งข้อมูล (You must accept terms and conditions)", "error")
            return redirect(url_for("submission_web.upload_form"))
        
        # Validate image
        if not lesion_image:
            flash("กรุณาอัปโหลดรูปภาพรอยโรค (Please upload a lesion image)", "error")
            return redirect(url_for("submission_web.upload_form"))
        
        # Create submission
        result = SubmissionService.create_submission(
            lesion_image_file=lesion_image,
            consent=consent,
            patient_id=patient_id,
            check_image_quality=True,
            notes=notes
        )
        
        if result['success']:
            flash("ส่งข้อมูลสำเร็จ (Submission successful)", "success")
            return redirect(url_for("submission_web.upload_form"))
        else:
            error_msg = result.get('error', 'เกิดข้อผิดพลาด')
            if 'consent' in error_msg.lower():
                flash("คุณต้องยอมรับข้อกำหนดและเงื่อนไขก่อนส่งข้อมูล", "error")
            elif 'quality' in error_msg.lower():
                flash("ภาพไม่ชัดหรือคุณภาพไม่เหมาะสม กรุณาถ่ายใหม่", "error")
            else:
                flash(f"เกิดข้อผิดพลาด: {error_msg}", "error")
            return redirect(url_for("submission_web.upload_form"))
            
    except Exception as e:
        flash(f"เกิดข้อผิดพลาด: {str(e)}", "error")
        return redirect(url_for("submission_web.upload_form"))