import bcrypt
from repositories.user_repository import UserRepository

class AuthService:

    @staticmethod
    def register_user(nombre, email, password):

        password_hash = bcrypt.hashpw(
            password.encode('utf-8'),
            bcrypt.gensalt()
        ).decode('utf-8')

        UserRepository.create_user(
            nombre,
            email,
            password_hash
        )

    @staticmethod
    def login_user(email, password):

        user = UserRepository.get_user_by_email(email)

        if not user:
            return None

        user_id, pw_hash = user
        pw_hash = pw_hash.encode('utf-8')

        if bcrypt.checkpw(password.encode('utf-8'), pw_hash):
            return user_id

        return None