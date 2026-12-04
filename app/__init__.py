from flask import Flask
from flask_cors import CORS
from .extensions import db, migrate

from .config import Config


def create_app():
    app = Flask(__name__)
    # load config
    app.config.from_object(Config)

    CORS(
        app,
        resources={
            r"/*": {
                "origins": "http://localhost:5173"
            }
        }

    )

    db.init_app(app)
    migrate.init_app(app, db)

    # Import models so Flask-Migrate can detect them
    from . import models

    # initialize extensions
    from app.documents import documents_bp
    app.register_blueprint(documents_bp)

    return app