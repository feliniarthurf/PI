from flask import Flask, render_template, request, redirect, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from protocolo_manchester import SistemaTriagem

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

triagem = SistemaTriagem()

class PacienteDB(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    cor_prioridade = db.Column(db.String(50), nullable=False)
    idade = db.Column(db.Integer, nullable=False)
    sintomas = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='Aguardando')
    entrada_paciente = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    pacientes = PacienteDB.query.order_by(PacienteDB.entrada_paciente.desc()).all()
    return render_template('index.html', pacientes=pacientes)

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome = request.form.get('nome')
    idade = request.form.get('idade')
    cor = request.form.get('prioridade') 
    sintomas = request.form.get('sintomas')
 
    novo_p = PacienteDB(nome=nome, idade=int(idade), cor_prioridade=cor, sintomas=sintomas)
    db.session.add(novo_p)
    db.session.commit()
    
    triagem.cadastrar_paciente(nome, cor)
    
    return redirect('/')

@app.route('/proximo', methods=['GET'])
def rota_proximo():
    paciente = triagem.atender_proximo()
    if paciente:
        return jsonify({"nome": paciente.nome, "cor": paciente.cor})
    return jsonify({"status": "Fila Vazia"}), 404

if __name__ == '__main__':
    app.run(debug=True)