from flask import Flask
from aidoc.frontend.webapp import register_web_blueprints

app = Flask(
    __name__,
    template_folder="aidoc/templates",
    static_folder="aidoc/static",
)

register_web_blueprints(app)

if __name__ == "__main__":
    app.run(debug=True)
