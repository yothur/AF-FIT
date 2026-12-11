from flask import Blueprint,jsonify, request
from flask_login import login_required, current_user
from services.ficha_service import visualizar_ficha_personal, criar_ficha, cadastrar_aluno, deletar_ficha, deletar_ficha_Inativas


personal_bp = Blueprint('personal', __name__, url_prefix='/personal')

@personal_bp.route('/princiapl')
@login_required
def pagina_inicial():
    if current_user.is_personal:
        return jsonify({
                    'sucesso': 'Você está na pagina inicial do aluno'
                }), 200
    return jsonify({
        'erro': 'Não autorizado!'
    }), 401

@personal_bp.route('/cadastrar/<int:usuario_id>', methods=['POST'])
@login_required
def cadastrar_alunos(usuario_id):
    if current_user.is_personal:
        try:
            cadastrar_aluno(usuario_id, current_user.id)
            return jsonify({
                'sucesso': 'aluno agora está com personal'
            }), 201
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro': 'Não autorizado!'
    }), 401


@personal_bp.route('/fichas/<int:aluno_id>')
@login_required
def pagina_fichas(aluno_id):
    if current_user.is_personal:
        try:
            return jsonify(
                visualizar_ficha_personal(aluno_id, current_user.id).to_dict()
            ), 200
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro':'Não autorizado!'
    })

@personal_bp.route('/fichas/<int:aluno_id>', methods=['POST'])
@login_required
def criar_fichas(aluno_id):
    if current_user.is_personal:
        try:
            dados = request.get_json()
            criar_ficha(current_user.id, aluno_id, dados.get('nome'), dados.get('dados')).to_dict()
            return jsonify({
                'sucesso': 'ficha criada'
            }), 200
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro':'Não autorizado!'
    })

@personal_bp.route('/deletar/<int:aluno_id>', methods=['DELETE'])
@login_required
def apagar_ficha(aluno_id):
    if current_user.is_personal:
        try:
            deletar_ficha(aluno_id)
            return jsonify({
                'sucesso':'ficha deletada'
            }), 200
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro':'Não autorizado!'
    }), 401

@personal_bp.route('/deletarinativas/<int:aluno_id>', methods=['DELETE'])
@login_required
def apagar_ficha_inativas(aluno_id):
    if current_user.is_personal:
        try:
            deletar_ficha_Inativas(aluno_id)
            return jsonify({
                'sucesso':'fichas inativas deletada'
            }), 200
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro':'Não autorizado!'
    }), 401

