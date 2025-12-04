from flask import Flask
from app.config import Config
from app.extensions import db, migrate

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # Import models so migrations can detect them
    from app.models.user import User
    from app.models.assessment_sentence import AssessmentSentence

    # Register routes
    from app.routes.auth_routes import auth_bp
    app.register_blueprint(auth_bp, url_prefix="/auth")

    from app.routes.assessment_routes import assessments_bp
    app.register_blueprint(assessments_bp, url_prefix="/api")

    return app
