from flask import Blueprint,request,jsonify
from services.usuario_services import cadastrar, buscarUsuario, cadastrarPersonal
from flask_login import login_required, current_user

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@login_required
def pagina_inicial():
    if current_user.is_admin:
        return jsonify({
            'sucesso': 'Você está na dashboard do admin'
        }), 200
    return jsonify({
        'erro': 'Não autorizado!'
    })

@admin_bp.route('/cadastrarusuario', methods=['POST'])
@login_required
def cadastrarusuario():
    if current_user.is_admin:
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
    return jsonify({
        'erro': 'Não autorizado!'
    })

@admin_bp.route('/cadastrarpersonal', methods=['POST'])
@login_required
def cadastrarpersonal():
    if current_user.is_admin:
        dados = request.get_json()
        try:
            cadastrarPersonal(dados.get('nome'), dados.get('email'), dados.get('senha'))
            return jsonify({
                'sucesso': 'Personal cadastrado com sucesso'
            }), 201
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro': 'Não autorizado!'
    })

@admin_bp.route('/listarusuarios')
@login_required
def listarusuarios():
    if current_user.is_admin:
        try:
            return jsonify([buscarUsuario(request.args.get('nome', ''))]), 200
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro': 'Não autorizado!'
    })