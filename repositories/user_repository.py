from utils.db import get_db_connection

class UserRepository:

    @staticmethod
    def create_user(nombre, email, password_hash):
        db = get_db_connection()
        cur = db.cursor()

        query = """
            INSERT INTO usuarios (nombre, email, password_hash)
            VALUES (%s, %s, %s)
        """

        cur.execute(query, (nombre, email, password_hash))
        db.commit()

        cur.close()
        db.close()

    @staticmethod
    def get_user_by_email(email):
        db = get_db_connection()
        cur = db.cursor()

        cur.execute(
            "SELECT id, password_hash FROM usuarios WHERE email = %s",
            (email,)
        )

        user = cur.fetchone()

        cur.close()
        db.close()

        return user