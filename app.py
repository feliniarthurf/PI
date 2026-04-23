from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from protocolo_manchester import SistemaTriagem, PacienteObjeto
from datetime import datetime

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

sistema = SistemaTriagem()

class Paciente(db.Model):
    __tablename__ = 'pacientes'
    id         = db.Column(db.Integer, primary_key=True)
    nome       = db.Column(db.String(100), nullable=False)
    cor        = db.Column(db.String(20),  nullable=False)
    prioridade = db.Column(db.Integer,     nullable=False)
    chegada    = db.Column(db.String(30),  nullable=False)
    status     = db.Column(db.String(20),  nullable=False, default='aguardando')

CORES_INFO = {
    'vermelho': {'label': 'Emergencia',    'tempo': '0 min'},
    'laranja':  {'label': 'Muito Urgente', 'tempo': '10 min'},
    'amarelo':  {'label': 'Urgente',       'tempo': '60 min'},
    'verde':    {'label': 'Pouco Urgente', 'tempo': '120 min'},
    'azul':     {'label': 'Nao Urgente',   'tempo': '240 min'},
}

def paciente_para_dict(p):
    info = CORES_INFO.get(p.cor, {'label': '-', 'tempo': '-'})
    return {
        'id': p.id,
        'nome': p.nome,
        'cor': p.cor,
        'prioridade': p.prioridade,
        'label': info['label'],
        'tempo': info['tempo'],
        'chegada': p.chegada,
        'status': p.status
    }

def recarregar_fila():
    sistema.fila.limpar()
    pacientes = Paciente.query.filter_by(status='aguardando').order_by(
        Paciente.prioridade, Paciente.chegada).all()
    for p in pacientes:
        obj = PacienteObjeto(p.nome, p.cor)
        obj.db_id = p.id
        sistema.fila.inserir(obj)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/pacientes', methods=['POST'])
def cadastrar_paciente():
    dados = request.get_json()
    nome = dados.get('nome', '').strip()
    cor  = dados.get('cor', '').strip().lower()
    if not nome or not cor:
        return jsonify({'erro': 'Nome e cor sao obrigatorios'}), 400
    if cor not in PacienteObjeto.MAPA_CORES:
        return jsonify({'erro': 'Cor invalida'}), 400
    chegada = datetime.now().isoformat()
    novo = Paciente(
        nome=nome,
        cor=cor,
        prioridade=PacienteObjeto.MAPA_CORES[cor],
        chegada=chegada,
        status='aguardando'
    )
    db.session.add(novo)
    db.session.commit()
    obj = PacienteObjeto(nome, cor)
    obj.db_id = novo.id
    sistema.fila.inserir(obj)
    return jsonify({'mensagem': 'Paciente cadastrado', 'paciente': paciente_para_dict(novo)}), 201

@app.route('/pacientes', methods=['GET'])
def listar_pacientes():
    pacientes = Paciente.query.filter_by(status='aguardando').order_by(
        Paciente.prioridade, Paciente.chegada).all()
    return jsonify({
        'total_aguardando': len(pacientes),
        'pacientes': [paciente_para_dict(p) for p in pacientes]
    })

@app.route('/fila/proximo', methods=['GET'])
def proximo_paciente():
    if sistema.fila.esta_vazia():
        return jsonify({'proximo_paciente': None})
    obj = sistema.fila.peek()
    p = db.session.get(Paciente, obj.db_id)
    return jsonify({'proximo_paciente': paciente_para_dict(p) if p else None})

@app.route('/fila/chamar', methods=['POST'])
def chamar_proximo():
    if sistema.fila.esta_vazia():
        return jsonify({'mensagem': 'Fila vazia'})
    obj = sistema.atender_proximo()
    p = db.session.get(Paciente, obj.db_id)
    if p:
        p.status = 'em_atendimento'
        db.session.commit()
    return jsonify({
        'mensagem': 'Paciente chamado',
        'paciente': paciente_para_dict(p) if p else {'nome': obj.nome},
        'pacientes_restantes': sistema.fila.tamanho()
    })

@app.route('/fila/finalizar/<int:paciente_id>', methods=['POST'])
def finalizar_atendimento(paciente_id):
    p = db.session.get(Paciente, paciente_id)
    if not p:
        return jsonify({'erro': 'Paciente nao encontrado'}), 404
    p.status = 'atendido'
    db.session.commit()
    return jsonify({'mensagem': f'Atendimento de {p.nome} finalizado.'})

with app.app_context():
    db.create_all()
    recarregar_fila()

if __name__ == '__main__':
    app.run(debug=True)