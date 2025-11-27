# aidoc/api/__init__.py
# from .v1.auth_api import bp as auth_api_bp
# from .v1.submission_api import bp as submission_api_bp
from .v1.image_quality_api import bp as image_quality_api_bp 

def register_api_blueprints(app):
    # app.register_blueprint(auth_api_bp)
    # app.register_blueprint(submission_api_bp)
    app.register_blueprint(image_quality_api_bp)  
