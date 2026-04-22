from protocolo_manchester import SistemaTriagem

s = SistemaTriagem()
print("--- Iniciando Cadastro ---")
s.cadastrar_paciente("Felipe", "vermelho")
s.cadastrar_paciente("Joao", "azul")
s.cadastrar_paciente("Maria", "amarelo")

print("--- Chamando da Fila ---")
p1 = s.atender_proximo()
if p1:
    print(f"Primeiro atendimento: {p1.nome} ({p1.cor})")
else:
    print("Fila vazia!")