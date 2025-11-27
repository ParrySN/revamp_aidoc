from flask import Flask
from aidoc.frontend.webapp import register_web_blueprints

app = Flask(
    __name__,
    template_folder="aidoc/templates",
    static_folder="aidoc/static",
)

register_web_blueprints(app)

# Register image quality API blueprint
from aidoc.api.v1.image_quality_api import bp as image_quality_bp
app.register_blueprint(image_quality_bp)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
