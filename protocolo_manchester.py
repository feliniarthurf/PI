import time
from min_heap import MinHeap

class PacienteObjeto:
    MAPA_CORES = {"vermelho": 1, "laranja": 2, "amarelo": 3, "verde": 4, "azul": 5}
    def __init__(self, nome, cor):
        self.nome = nome
        self.cor = cor.lower()
        self.prioridade = self.MAPA_CORES.get(self.cor, 5)
        self.timestamp = time.time()
    def __lt__(self, outro):
        if self.prioridade != outro.prioridade:
            return self.prioridade < outro.prioridade
        return self.timestamp < outro.timestamp

class SistemaTriagem:
    def __init__(self):
        self.fila = MinHeap()
    def cadastrar_paciente(self, nome, cor):
        novo = PacienteObjeto(nome, cor)
        self.fila.inserir(novo)
    def atender_proximo(self):
        return self.fila.extrair_minimo()