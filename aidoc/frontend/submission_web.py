# aidoc/frontend/submission_web.py
from flask import Blueprint, render_template, request, redirect, url_for, flash

bp = Blueprint("submission_web", __name__, url_prefix="/submission")


@bp.get("/upload")
def upload_form():
    # ต้นแบบ: แค่ render หน้า
    return render_template("pages/submission_form.html", active_page="submission")


@bp.post("/upload")
def upload_submit():
    file = request.files["lesion_image"]
    
    save_path = save_file(file)   # คุณเขียนเองหรือใช้ utils
    
    quality = ImageService().validate_image(save_path)

    if not quality["is_good"]:
        flash("ภาพไม่ชัด กรุณาถ่ายใหม่", "error")
        return redirect(url_for("submission_web.upload_form"))