from ..models.user_model import User, UserIn
from ..services.dbServices import createUser, readUser, readAccount

class AuthServices():
    # register
    @staticmethod
    def register(user: User):
        # create a new user
        try:
            new_user = createUser(user=user)
            return new_user
        except Exception as e:
            print("Register Error:", e)
            return None

    # login user
    @staticmethod
    def login(email, password):
        try:
            return readUser(email, password)
        except Exception as e:
            print("Login Error:", e)
            return None, None, None


