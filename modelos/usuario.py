from configdb import db
from flask_login import UserMixin

class Usuario(UserMixin, db.Model):

    __tablename__ = "usuario"

    id = db.Column(db.Integer, primary_key = True)
    nome = db.Column(db.String(150), nullable = False)
    email = db.Column(db.String(150), nullable = False) 
    senha = db.Column(db.String(255), nullable = False)
    tipo = db.Column(db.String(150), default = "usuario")

    @property
    def is_admin(self):
        return self.tipo == "admin"

    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'email': self.email,
            'senha': self.senha,
            'tipo': self.tipo
        }