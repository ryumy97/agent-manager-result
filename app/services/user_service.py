from app import db
from app.models.user import User
from werkzeug.exceptions import NotFound, BadRequest

class UserService:
    def get_users(self):
        try:
            users = User.query.all()
            return [user.to_dict() for user in users]
        except Exception as e:
            # Log the error appropriately in a real application
            print(f"Error getting users: {e}")
            raise

    def create_user(self, username, email):
        if not username or not email:
            raise BadRequest("Username and email are required.")
        
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            raise BadRequest(f"Username '{username}' already exists.")
        
        existing_email = User.query.filter_by(email=email).first()
        if existing_email:
            raise BadRequest(f"Email '{email}' already exists.")

        try:
            new_user = User(username=username, email=email)
            db.session.add(new_user)
            db.session.commit()
            return new_user.to_dict()
        except Exception as e:
            db.session.rollback()
            # Log the error appropriately
            print(f"Error creating user: {e}")
            raise

    def get_user_by_id(self, user_id):
        user = User.query.get(user_id)
        if not user:
            raise NotFound(f"User with id {user_id} not found.")
        return user.to_dict()

    def update_user(self, user_id, username=None, email=None):
        user = User.query.get(user_id)
        if not user:
            raise NotFound(f"User with id {user_id} not found.")

        if username and username != user.username:
            existing_user = User.query.filter_by(username=username).first()
            if existing_user:
                raise BadRequest(f"Username '{username}' already exists.")
            user.username = username
        
        if email and email != user.email:
            existing_email = User.query.filter_by(email=email).first()
            if existing_email:
                raise BadRequest(f"Email '{email}' already exists.")
            user.email = email

        if username is None and email is None:
             raise BadRequest("No update fields provided.")

        try:
            db.session.commit()
            return user.to_dict()
        except Exception as e:
            db.session.rollback()
            # Log the error appropriately
            print(f"Error updating user: {e}")
            raise

    def delete_user(self, user_id):
        user = User.query.get(user_id)
        if not user:
            raise NotFound(f"User with id {user_id} not found.")
        
        try:
            db.session.delete(user)
            db.session.commit()
            return {"message": f"User with id {user_id} deleted successfully."}
        except Exception as e:
            db.session.rollback()
            # Log the error appropriately
            print(f"Error deleting user: {e}")
            raise
