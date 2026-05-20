from flask import Blueprint, jsonify, request

from services.sensor_service import SensorService

sensor_bp = Blueprint('sensor', __name__)

@sensor_bp.route('/api/datos')
def api_datos():

    datos = SensorService.get_dashboard_data()

    return jsonify([list(r) for r in datos])


@sensor_bp.route('/api/analisis')
def api_analisis():

    rango = request.args.get('rango', '24h')

    desde = request.args.get('desde')
    hasta = request.args.get('hasta')

    datos = SensorService.get_analysis_by_range(
        rango,
        desde,
        hasta
    )

    return jsonify(datos)