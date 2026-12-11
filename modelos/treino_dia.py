from configdb import db

class TreinoDia(db.Model):

    __tablename__ = "treino_dia"

    id = db.Column(db.Integer, primary_key = True)
    nome = db.Column(db.String(150), nullable = False)
    dia = db.Column(db.Integer, nullable=False)
    ficha_id = db.Column(db.Integer, db.ForeignKey("ficha.id"), nullable=False)

    exercicios = db.relationship("TreinoExercicio", backref=db.backref("treino_dia.id"), lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'dia': self.dia,
            'ficha_id': self.ficha_id,
            'exercicios': [exercicio.to_dict() for exercicio in self.exercicios]
        }