from datetime import datetime, timedelta
from repositories.sensor_repository import SensorRepository

class SensorService:

    @staticmethod
    def get_dashboard_data():
        return SensorRepository.get_last_readings()

    @staticmethod
    def get_analysis_by_range(rango, desde=None, hasta=None):

        ahora = datetime.now()

        if rango == '24h':
            desde = ahora - timedelta(hours=24)
            hasta = ahora

        elif rango == '7d':
            desde = ahora - timedelta(days=7)
            hasta = ahora

        elif rango == '30d':
            desde = ahora - timedelta(days=30)
            hasta = ahora

        return SensorRepository.get_analysis_data(desde, hasta)