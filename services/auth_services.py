from repository.usuariodao import UsuarioDAO
from flask_login import login_user

def logar(email, senha):
    usuario = UsuarioDAO.buscar_por_email(email)
    if not usuario:
        raise ValueError("Erro ao fazer login")
    elif usuario.senha == senha and usuario.is_admin:
        login_user(usuario)
    else:
        raise ValueError("Erro ao fazer login")