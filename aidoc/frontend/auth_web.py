from flask import Blueprint, render_template, request, redirect, url_for

bp = Blueprint("auth_web", __name__, url_prefix="/auth")

@bp.get("/login")
def login_form():
    return render_template("pages/login.html")

@bp.post("/login")
def login_submit():
    # TODO: logic
    return "OK"
