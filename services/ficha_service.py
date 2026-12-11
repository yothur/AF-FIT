from repository.fichadao import FichaDAO
from repository.usuariodao import UsuarioDAO
from modelos.ficha import Ficha
from modelos.treino_dia import TreinoDia
from modelos.treino_exercicio import TreinoExercicio

def cadastrar_aluno(aluno_id, personal_id):
    aluno= UsuarioDAO.buscar_por_id(aluno_id)
    if not aluno:
        raise ValueError("aluno não encontrado")
    if aluno.plano.is_expired:
        raise ValueError("O aluno nao tem plano ativo")
    if aluno.personal_id is not None:
        raise ValueError("Esse aluno já tem personal")
    return UsuarioDAO.adicionar_aluno(aluno_id, personal_id)

def criar_ficha(personal_id, aluno_id, nome, dados):
    aluno = UsuarioDAO.buscar_por_id(aluno_id)
    if not aluno:
        raise ValueError("Aluno não encontrado")
    if aluno.personal_id != personal_id:
        raise ValueError("Esse aluno nao é seu")
    if aluno.plano.is_expired:
        raise ValueError("O aluno nao tem plano ativo")
    ficha = Ficha(aluno_id=aluno.id, nome = nome)
    for dado in dados:
        if not 1 <= dado.get('dia') <=7:
            raise ValueError("Os dias precisam ser de 1 a 7")
        treino_dia = TreinoDia(nome = dado.get('nome'), dia = dado.get('dia'))
        for exercicio in dado.get('exercicios'):
            for existe in treino_dia.exercicios:
                if existe.nome == exercicio.get('nome'):
                    raise ValueError("Esse exercício ja foi passado")
            treino_exercicio = TreinoExercicio(
                nome=exercicio.get('nome'),
                series=exercicio.get('series'),
                repeticoes=exercicio.get('repeticoes')
            )
            treino_dia.exercicios.append(treino_exercicio)
        ficha.dias.append(treino_dia)
    FichaDAO.desativarFicha(aluno.id)
    return FichaDAO.salvar(ficha)

def visualizar_ficha_personal(aluno_id, personal_id):
    aluno = UsuarioDAO.buscar_por_id(aluno_id)
    if not aluno:
        raise ValueError ("Aluno não encontrado")
    if aluno.personal_id != personal_id:
        raise ValueError("Esse aluno nao é seu")
    ficha = FichaDAO.buscarFicha(aluno.id)
    if not ficha:
        raise ValueError("Esse aluno nao tem ficha")
    return ficha

def visualizar_ficha_aluno(aluno_id):
    aluno = UsuarioDAO.buscar_por_id(aluno_id)
    if not aluno:
        raise ValueError ("Aluno não encontrado")
    if aluno.plano.is_expired:
        raise ValueError("O aluno nao tem plano ativo")
    ficha = FichaDAO.buscarFicha(aluno.id)
    if not ficha:
        raise ValueError("Esse aluno nao tem ficha")
    return ficha

def deletar_ficha(aluno_id):
    aluno = UsuarioDAO.buscar_por_id(aluno_id)
    if not aluno:
        raise ValueError("Aluno nao encontrado")
    ficha = FichaDAO.buscarFicha(aluno.id)
    if not ficha:
        raise ValueError("Esse aluno nao tem ficha")
    return FichaDAO.deletar(ficha, aluno_id)

def deletar_ficha_Inativas(aluno_id):
    aluno = UsuarioDAO.buscar_por_id(aluno_id)
    if not aluno:
        raise ValueError("Aluno nao encontrado")
    ficha = FichaDAO.buscarFichaInativas(aluno.id)
    if not ficha:
        raise ValueError("Esse aluno nao tem fichas inativas")
    return FichaDAO.deletarInativas(aluno_id)

