from configdb import db
from modelos.plano import Plano

class PlanoDAO:
    @staticmethod
    def renovar_plano(id, escolha):
        plano = Plano.query.filter_by(usuario_id=id).first()
        plano.renew(escolha)
        db.session.commit()
