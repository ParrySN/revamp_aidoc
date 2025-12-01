from flask import Flask
from aidoc.frontend.webapp import register_web_blueprints
from aidoc.core.config import Config
from aidoc.core.db import db

app = Flask(
    __name__,
    template_folder="aidoc/templates",
    static_folder="aidoc/static",
)

# Load configuration
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()

# Register web blueprints
register_web_blueprints(app)

# Register API blueprints
from aidoc.api.v1.image_quality_api import bp as image_quality_bp
from aidoc.api.v1.submission_api import bp as submission_bp

app.register_blueprint(image_quality_bp)
app.register_blueprint(submission_bp)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
