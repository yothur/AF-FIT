from flask import Blueprint, request, jsonify
from modelos.usuario import Usuario
from flask_login import login_required, current_user
from services.plano_services import renovacao_plano, remocao_plano

planos_bp = Blueprint('planos', __name__, url_prefix='/planos')

@planos_bp.route('/')
@login_required
def pagina_planos():
    return jsonify({
        'sucesso': 'Você está na página dos planos'
    }), 200

@planos_bp.route('/renovar/<int:usuario_id>', methods=['POST'])
@login_required
def renovar_plano(usuario_id):
    if current_user.is_admin:
        dados = request.get_json()
        try:
            renovacao_plano(usuario_id, dados.get('escolha'))
            return jsonify({
                'sucesso': f'plano renovado com sucesso para: {Usuario.query.get(usuario_id).email} '
            }), 201
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro': 'Não autorizado!'
    })

@planos_bp.route('/remover/<int:usuario_id>', methods=['POST'])
@login_required
def remover_plano(usuario_id):
    if current_user.is_admin:
        try:
            remocao_plano(usuario_id)
            return jsonify({
                'sucesso': f'plano removido com sucesso para: {Usuario.query.get(usuario_id).email}'
            }), 200
        except ValueError as error:
            return jsonify({
                'erro': str(error)
            }), 400
    return jsonify({
        'erro': 'Não autorizado!'
    })