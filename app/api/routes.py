from flask import request
from flask_restful import Resource
from app import db
from app.models.user import User
from app.services.user_service import UserService
from werkzeug.exceptions import BadRequest, NotFound

class UserListResource(Resource):
    def __init__(self):
        self.user_service = UserService()
        super().__init__()

    def get(self):
        try:
            users = self.user_service.get_users()
            return users, 200
        except Exception as e:
            return {"message": str(e)}, 500

    def post(self):
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')

        try:
            new_user = self.user_service.create_user(username, email)
            return new_user, 201
        except BadRequest as e:
            return {"message": str(e)}, 400
        except Exception as e:
            return {"message": str(e)}, 500

class UserResource(Resource):
    def __init__(self):
        self.user_service = UserService()
        super().__init__()

    def get(self, user_id):
        try:
            user = self.user_service.get_user_by_id(user_id)
            return user, 200
        except NotFound as e:
            return {"message": str(e)}, 404
        except Exception as e:
            return {"message": str(e)}, 500

    def put(self, user_id):
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')

        try:
            updated_user = self.user_service.update_user(user_id, username, email)
            return updated_user, 200
        except BadRequest as e:
            return {"message": str(e)}, 400
        except NotFound as e:
            return {"message": str(e)}, 404
        except Exception as e:
            return {"message": str(e)}, 500

    def delete(self, user_id):
        try:
            message = self.user_service.delete_user(user_id)
            return message, 200
        except NotFound as e:
            return {"message": str(e)}, 404
        except Exception as e:
            return {"message": str(e)}, 500
