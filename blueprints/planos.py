from flask import Blueprint, render_template, request, flash
from modelos.usuario import Usuario
from flask_login import login_required
from services.plano_services import criar_plano, renovacao_plano, remocao_plano

planos_bp = Blueprint('planos', __name__, url_prefix='/planos')

@planos_bp.route('/')
@login_required
def pagina_planos():
    return render_template('planos.html')

@planos_bp.route('/novo/<int:usuario_id>', methods=['GET', 'POST'])
@login_required
def novo_plano(usuario_id):
    if request.method == 'POST':
        try:
            criar_plano(usuario_id, request.form.get('escolha'))
            flash('Plano Cadastrado.', 'sucesso')
        except ValueError as error:
            flash(str(error), 'erro')
        return render_template('principal.html')
    return render_template('novo_plano.html', usuario=Usuario.query.get(usuario_id))


@planos_bp.route('/renovar/<int:usuario_id>', methods=['GET', 'POST'])
@login_required
def renovar_plano(usuario_id):
    if request.method == 'POST':
        try:
            renovacao_plano(usuario_id, request.form.get('escolha'))
            flash('Plano Renovado!', 'sucesso')
        except ValueError as error:
            flash(str(error), 'erro')
        return render_template('principal.html')
    return render_template('novo_plano.html', usuario=Usuario.query.get(usuario_id))


@planos_bp.route('/remover/<int:usuario_id>', methods=['GET', 'POST'])
@login_required
def remover_plano(usuario_id):
    if request.method == 'POST':
        try:
            remocao_plano(usuario_id)
            flash('Plano removido!', 'sucesso')
        except ValueError as error:
            flash(str(error), 'erro')
        return render_template('principal.html')
    return render_template('remocao_plano.html', usuario=Usuario.query.get(usuario_id))