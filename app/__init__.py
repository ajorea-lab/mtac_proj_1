import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager

db = SQLAlchemy()
jwt = JWTManager()

def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY='Angel-Reese-005-Is-My-Goat-Confirmed',
        JWT_SECRET_KEY='Dyson-Daniels-05-Is-My-Goat-Confirmed',
        SQLALCHEMY_DATABASE_URI='sqlite:///mtac.db',
        SQLALCHEMY_TRACK_MODIFICATIONS = False,
    )

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)

    # ensure the instance folder exists
    os.makedirs(app.instance_path, exist_ok=True)


    from . import db
    db.init_app(app)
    jwt.init_app(app)

    from .routes import api

    app.register_blueprint(api)
    
    return app
