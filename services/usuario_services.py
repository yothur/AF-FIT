from repository.usuariodao import UsuarioDAO
from modelos.usuario import Usuario

def validar_senha(senha):
    if len(senha) < 8:
        raise ValueError("Senha simples, coloque no mínimo 8 caracteres")
    
def cadastrar(nome, email, senha, escolha):
    usuario = UsuarioDAO.buscar_por_email(email)
    if usuario:
        raise ValueError("Usuario Existente")
    if not nome or not email or not escolha:
        raise ValueError("Preencha os campos")
    if not validar_senha(senha):
        return UsuarioDAO.salvar(Usuario(nome=nome, email=email, senha=senha), escolha)

def cadastrar_personal(nome, email, senha):
    usuario = UsuarioDAO.buscar_por_email(email)
    if usuario:
        raise ValueError("Usuario Existente")
    if not nome or not email:
        raise ValueError("Preencha os campos")
    if not validar_senha(senha):
        return UsuarioDAO.salvar_personal(Usuario(nome=nome, email=email, senha=senha, tipo="personal"))

def buscar_usuario(nome):
    planos_ativos = []
    planos_inativos = []
    for usuario in UsuarioDAO.listar_usuarios():
        if not usuario.is_admin and not usuario.is_personal:
            if not nome or nome in usuario.nome:
                if usuario.plano.is_expired:
                    planos_inativos.append(usuario)
                else:
                    planos_ativos.append(usuario)
    if len(planos_ativos) == 0 and len(planos_inativos) == 0 and nome:
        raise ValueError("Usuário não encontrado!")
    if len(planos_ativos) == 0 and len(planos_inativos) == 0:
        raise ValueError("Sem usuários no sistema")
    else:
        return {
            'planos_ativos': [u.to_dict() for u in planos_ativos],
            'planos_inativos': [u.to_dict() for u in planos_inativos]
        }

def edita_senha(email, nova_senha):
    aluno = UsuarioDAO.buscar_por_email(email)
    if not aluno:
        raise ValueError("Usuario nao encontrado")
    if not validar_senha(nova_senha):
        return UsuarioDAO.editar_senha(email, nova_senha)
