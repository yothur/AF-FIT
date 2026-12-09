from repository.usuariodao import UsuarioDAO
from modelos.usuario import Usuario

def validarSenha(senha):
    if len(senha) < 8:
        raise ValueError("Senha simples, coloque no mínimo 8 caracteres")
    
def cadastrar(nome, email, senha):
    usuario = UsuarioDAO.buscar_por_email(email)
    if usuario:
        raise ValueError("Usuario Existente")
    if not validarSenha(senha):
        return UsuarioDAO.salvar(Usuario(nome=nome, email=email, senha=senha))
