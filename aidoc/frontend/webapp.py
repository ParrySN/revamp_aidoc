from .auth_web import bp as auth_web_bp
from .submission_web import bp as submission_web_bp

def register_web_blueprints(app):
    app.register_blueprint(auth_web_bp)
    app.register_blueprint(submission_web_bp)
