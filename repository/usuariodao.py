from configdb import db
from modelos.usuario import Usuario
from modelos.plano import Plano

class UsuarioDAO:
    @staticmethod
    def salvar(usuario, escolha):
        db.session.add(usuario)
        db.session.flush()
        db.session.add(Plano(usuario_id=usuario.id, escolha=escolha))
        db.session.commit()

    @staticmethod
    def listar_usuarios():
        return Usuario.query.all()

    @staticmethod
    def buscar_por_email(email):
        return Usuario.query.filter_by(email=email).first()

    @staticmethod
    def buscar_por_id(id):
        return Usuario.query.filter_by(id=id).first()