from flask import Blueprint,jsonify, request
from flask_login import login_required, current_user
from services.ficha_service import visualizar_ficha_aluno
from services.usuario_services import edita_senha

aluno_bp = Blueprint('aluno', __name__, url_prefix='/aluno')

@aluno_bp.route('/principal')
@login_required
def pagina_inicial():
    if current_user.is_aluno:
        return jsonify({
            'sucesso': 'Você está na pagina inicial do aluno'
        }), 200
    return jsonify({
        'erro': 'Não autorizado!'
    }), 401

@aluno_bp.route('/plano')
@login_required
def pagina_planos():
    if current_user.is_aluno:
        return jsonify({
            'sucesso': f'Seu plano: {current_user.plano.escolha} '
        }), 200
    return jsonify({
        'erro':'Não autorizado!'
    }), 401

@aluno_bp.route('/ficha')
@login_required
def visualizar_ficha():
    if current_user.is_aluno:
        try:
            return jsonify(
                visualizar_ficha_aluno(current_user.id).to_dict()
            ), 200
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro':'Não autorizado!'
    }), 401

@aluno_bp.route('/editarsenha', methods=['PATCH'])
@login_required
def editar_senha():
    if current_user.is_aluno:
        dados = request.get_json()
        try:
            edita_senha(dados.get('email'), dados.get('nova_senha'))
            return jsonify({
                'sucesso': 'senha alterada'
            }), 200
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro': 'Não autroziado!'
    }), 401

