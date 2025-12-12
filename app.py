from flask import Flask
from aidoc.frontend.webapp import register_web_blueprints

app = Flask(
    __name__,
    template_folder="aidoc/templates",
    static_folder="aidoc/static",
)

# Database configuration
app.config['DB_HOST'] = 'localhost'
app.config['DB_DATABASE'] = 'aidoc_development'
app.config['DB_USER'] = 'root'
app.config['DB_PASSWORD'] = 'root'

register_web_blueprints(app)

# Register API blueprints
from aidoc.api.v1.image_quality_api import bp as image_quality_bp
from aidoc.api.v1.submission_api import bp as submission_api_bp

app.register_blueprint(image_quality_bp)
app.register_blueprint(submission_api_bp)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
