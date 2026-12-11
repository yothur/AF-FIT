from functools import wraps

from flask import Blueprint,request,jsonify
from services.usuario_services import cadastrar, buscar_usuario, cadastrar_personal
from flask_login import login_required, current_user

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(view):
    @wraps(view)
    @login_required
    def wrapped(*args, **kwargs):
        if not current_user.is_admin:
            return jsonify({'erro': 'Acesso restrito a administradores'}), 403
        return view(*args, **kwargs)
    return wrapped

@admin_bp.route('/dashboard')
@admin_required
def pagina_inicial():
    return jsonify({
        'sucesso': 'Você está na dashboard do admin'
    }), 200

@admin_bp.route('/cadastrarusuario', methods=['POST'])
@admin_required
def cadastrarusuario():
    dados = request.get_json()
    try:
        cadastrar(dados.get('nome'), dados.get('email'), dados.get('senha'), dados.get('escolha'))
        return jsonify({
            'sucesso': 'Usuário cadastrado com sucesso'
        }), 201
    except ValueError as error:
        return jsonify({
            'erro': str(error)
        }), 400


@admin_bp.route('/cadastrarpersonal', methods=['POST'])
@admin_required
def cadastrarpersonal():
    dados = request.get_json()
    try:
        cadastrar_personal(dados.get('nome'), dados.get('email'), dados.get('senha'))
        return jsonify({
            'sucesso': 'Personal cadastrado com sucesso'
        }), 201
    except ValueError as error:
        return jsonify({
            'erro': str(error)
        }), 400

@admin_bp.route('/listarusuarios')
@admin_required
def listarusuarios():
    try:
        return jsonify([buscar_usuario(request.args.get('nome', ''))]), 200
    except ValueError as error:
        return jsonify({
            'erro': str(error)
        }), 400