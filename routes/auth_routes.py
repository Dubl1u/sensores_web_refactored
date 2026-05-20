from flask import Blueprint, render_template, request, redirect, url_for, session

from services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/registro', methods=['GET', 'POST'])
def registro():

    if request.method == 'POST':

        nombre = request.form['nombre']
        email = request.form['email']
        password = request.form['password']

        try:
            AuthService.register_user(
                nombre,
                email,
                password
            )

            return redirect(url_for('auth.login'))

        except Exception as e:
            return f"Error al registrar: {str(e)}"

    return render_template('registro.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        user_id = AuthService.login_user(email, password)

        if user_id:
            session['user_id'] = user_id
            return redirect(url_for('views.dashboard'))

        return "Credenciales inválidas", 401

    return render_template('login.html')


@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))