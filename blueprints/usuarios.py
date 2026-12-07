from flask import Blueprint, render_template, request, flash
from services.usuario_services import cadastrar
from repository.usuariodao import UsuarioDAO
from flask_login import login_required

usuarios_bp = Blueprint('usuarios', __name__)


@usuarios_bp.route('/principal')
@login_required
def pagina_inicial():
    return render_template('principal.html')

@usuarios_bp.route('/cadastrarusuario', methods=['GET', 'POST'])
@login_required
def cadastrarusuario():
    if request.method == 'GET':
        return render_template('cadastrarusuario.html')
    try:
        cadastrar(request.form.get('nome'), request.form.get('email'))
        return render_template('principal.html', msg="Usuário Cadastrado!")
    except ValueError as error:
        flash(str(error), 'erro')
        return render_template('principal.html')


@usuarios_bp.route('/listarusuarios')
@login_required
def listarusuarios():
    return render_template('listarusuarios.html', usuarios=UsuarioDAO.listar_usuarios())