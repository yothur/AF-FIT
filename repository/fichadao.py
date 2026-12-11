from configdb import db
from modelos.ficha import Ficha

class FichaDAO:
    @staticmethod
    def salvar(ficha):
        db.session.add(ficha)
        db.session.commit()
        return ficha

    @staticmethod
    def buscarFicha(aluno):
        return Ficha.query.filter_by(aluno_id = aluno, ativa = True).first()

    @staticmethod
    def desativarFicha(aluno):
        ficha = Ficha.query.filter_by(aluno_id = aluno, ativa = True).first()
        if ficha is not None:
            ficha.ativa = False
        return ficha

    @staticmethod
    def deletarTodas(ficha, aluno_id):
        ficha = Ficha.query.filter_by(aluno_id = aluno_id, ativa = True).first()
        for dia in ficha.dias:
            for exercicio in dia.exercicios:
                db.session.delete(exercicio)
            db.session.delete(dia)
        db.session.delete(ficha)
        db.session.commit()

    @staticmethod
    def deletarInativas(aluno_id):
        fichas = Ficha.query.filter_by(aluno_id = aluno_id, ativa = False).all()
        for ficha in fichas:
            for dia in ficha.dias:
                for exercicio in dia.exercicios:
                    db.session.delete(exercicio)
                db.session.delete(dia)
            db.session.delete(ficha)
        db.session.commit()

    @staticmethod
    def buscarFichaInativas(aluno):
            return Ficha.query.filter_by(aluno_id = aluno, ativa = False).all()
