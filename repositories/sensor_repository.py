from utils.db import get_db_connection

class SensorRepository:

    @staticmethod
    def get_last_readings(limit=20):
        db = get_db_connection()
        cur = db.cursor()

        cur.execute(
            "SELECT * FROM lecturas ORDER BY fecha DESC LIMIT %s",
            (limit,)
        )

        rows = cur.fetchall()

        cur.close()
        db.close()

        return rows

    @staticmethod
    def get_analysis_data(desde, hasta):
        db = get_db_connection()
        cur = db.cursor(dictionary=True)

        query = """
            SELECT *
            FROM lecturas
            WHERE fecha BETWEEN %s AND %s
            ORDER BY fecha ASC
        """

        cur.execute(query, (desde, hasta))

        datos = cur.fetchall()

        cur.close()
        db.close()

        return datos

    @staticmethod
    def save_sensor_data(values):
        db = get_db_connection()
        cur = db.cursor()

        query = """
            INSERT INTO lecturas
            (fecha, temp_dht, humedad, temp_bmp, presion, luz)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        cur.execute(query, values)
        db.commit()

        cur.close()
        db.close()