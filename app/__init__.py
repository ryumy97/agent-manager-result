from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_restful import Api
from dotenv import load_dotenv
import os

load_dotenv()

db = SQLAlchemy()
migrate = Migrate()
api = Api()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///site.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
    migrate.init_app(app, db)
    api.init_app(app)

    from .api.routes import UserListResource, UserResource
    api.add_resource(UserListResource, '/api/v1/users')
    api.add_resource(UserResource, '/api/v1/users/<int:user_id>')

    # Import models here to ensure they are registered with SQLAlchemy
    from .models import user

    return app
