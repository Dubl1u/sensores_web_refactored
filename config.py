class Config:
    SECRET_KEY = "1000564655"

    DB_CONFIG = {
        "host": "localhost",
        "user": "root",
        "password": "",
        "database": "sensores"
    }

    ARDUINO_PORT = "COM3"
    BAUD_RATE = 9600