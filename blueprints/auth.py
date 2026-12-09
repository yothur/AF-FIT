from flask import Blueprint,request, jsonify
from services.auth_services import logar
from flask_login import login_required, logout_user, current_user

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/')
def pagina_principal():
    if current_user.is_authenticated:
        return jsonify({
            'sucesso': 'Você está autenticado'
        }), 200
    return jsonify({'erro': 'Você não está autenticado'}),401

@auth_bp.route('/login', methods=['POST'])
def login():
    dados = request.get_json()
    try:
        logar(dados.get('email').strip(), dados.get('senha').strip())
        return jsonify({
            'sucesso': 'login realizado'
        }), 200
    except ValueError as error:
        return jsonify({
            'erro' : str(error)
        }), 400

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return jsonify({
        'sucesso': 'logout com sucesso'
    }),200