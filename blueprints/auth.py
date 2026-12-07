from flask import Blueprint, render_template, request, flash
from services.auth_services import logar
from flask_login import login_required, logout_user, current_user

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/')
def pagina_principal():
    if current_user.is_authenticated:
        return render_template('principal.html')
    return render_template('index.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "GET":
        return render_template('index.html')
    try:
        logar(request.form.get('email').strip(), request.form.get('senha').strip())
        return render_template('principal.html')
    except ValueError as error:
        flash(str(error), 'erro')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return render_template('index.html')