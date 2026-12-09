from flask import Blueprint,request,jsonify
from services.usuario_services import cadastrar
from repository.usuariodao import UsuarioDAO
from flask_login import login_required

usuarios_bp = Blueprint('usuarios', __name__)


@usuarios_bp.route('/principal')
@login_required
def pagina_inicial():
    return jsonify({
        'sucesso': 'Você está na página principal'
    }), 200

@usuarios_bp.route('/cadastrarusuario', methods=['POST'])
@login_required
def cadastrarusuario():
    dados = request.get_json()
    try:
        cadastrar(dados.get('nome'), dados.get('email'), dados.get('senha'))
        return jsonify({
            'sucesso': 'Usuário cadastrado com sucesso'
        }), 201
    except ValueError as error:
        return jsonify({
            'erro': str(error)
        }), 409


@usuarios_bp.route('/listarusuarios')
@login_required
def listarusuarios():
    usuarios = UsuarioDAO.listar_usuarios()
    return jsonify([u.to_dict() for u in usuarios]), 200