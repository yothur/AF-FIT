from configdb import db

class TreinoExercicio(db.Model):

    __tablename__ = "treino_exercicio"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(150), nullable = False)
    series = db.Column(db.Integer, nullable = False)
    repeticoes = db.Column(db.Integer, nullable = False)
    treino_dia_id = db.Column(db.Integer, db.ForeignKey("treino_dia.id"), nullable = False)

    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'series': self.series,
            'repeticoes': self.repeticoes,
            'treino_dia_id': self.treino_dia_id
        }