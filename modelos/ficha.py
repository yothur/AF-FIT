from configdb import db

class Ficha(db.Model):

    __tablename__ = "ficha"

    id = db.Column(db.Integer, primary_key = True)
    nome = db.Column(db.String(150), nullable = False)
    ativa = db.Column(db.Boolean, default = True)
    aluno_id = db.Column(db.Integer, db.ForeignKey("usuario.id"),nullable=False)

    dias = db.relationship("TreinoDia", backref=db.backref("ficha"), lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'ativa': self.ativa,
            'aluno_id': self.aluno_id,
            'dias': [dia.to_dict() for dia in self.dias]
        }