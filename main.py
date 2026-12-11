from flask import Flask, jsonify
from flask_login import LoginManager
from configdb import db
from dotenv import load_dotenv
load_dotenv()
from enviaremail import avisar_planos_a_vencer
from blueprints.admin import admin_bp
from blueprints.auth import auth_bp
from blueprints.planos import planos_bp
from blueprints.aluno import aluno_bp
from blueprints.personal import personal_bp
from repository.usuariodao import UsuarioDAO
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app, resources={
    r"/api/*": {
        "origins": [
            "http://localhost:5173",
            "http://127.0.0.1:5173"
        ]
    }
})
login_manager = LoginManager(app)

app.secret_key = os.getenv("SECRET_KEY")

# [CONECTAR COM O BANCO] - app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql+psycopg2://usuario:senha@localhost:5432/nome-do-banco'

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql+psycopg2://postgres:femtogodhand8@localhost:5432/AFFIT'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True

db.init_app(app)

@login_manager.user_loader
def user_loader(id):
    usuario = UsuarioDAO.buscar_por_id(id)
    return usuario

@login_manager.unauthorized_handler
def user_nao_logado():
    return jsonify({
        'erro': 'você não está logado'
    }), 401


app.register_blueprint(admin_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(planos_bp)
app.register_blueprint(aluno_bp)
app.register_blueprint(personal_bp)


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    with app.app_context():
        avisar_planos_a_vencer()
    app.run()

#host='0.0.0.0', port=5000