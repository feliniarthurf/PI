from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Paciente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    prioridade = db.Column(db.String(50), nullable=False)
    idade = db.Column(db.Integer, nullable=False)
    sintomas = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='Aguardando')
    entrada_paciente = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Paciente {self.nome}>'

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    pacientes = Paciente.query.order_by(Paciente.prioridade.desc(), Paciente.entrada_paciente.asc()).all()
    return render_template('index.html', pacientes=pacientes)

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome = request.form.get('nome')
    idade = request.form.get('idade')
    prioridade = request.form.get('prioridade')
    sintomas = request.form.get('sintomas')
    
    novo_paciente = Paciente(
        nome=nome, 
        idade=int(idade), 
        prioridade=prioridade,
        sintomas=sintomas
    )
    db.session.add(novo_paciente)
    db.session.commit()
    
    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)