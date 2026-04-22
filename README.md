# 🏥 Sistema de Triagem Hospitalar - URI Erechim

Este projeto foi desenvolvido como parte do **Projeto Integrador III** do curso de Ciência da Computação. O objetivo é simular um sistema de triagem utilizando o **Protocolo de Manchester** e a estrutura de dados **Min-Heap**.

## 🚀 Tecnologias Utilizadas
* **Linguagem:** Python
* **Framework Web:** Flask
* **Banco de Dados:** SQLite (com SQLAlchemy)
* **Estrutura de Dados:** Min-Heap (Implementação Manual)

## 🧠 O Algoritmo
O coração do sistema é uma **Fila de Prioridade** baseada em uma Min-Heap.

### Protocolo de Manchester
Diferente de uma fila comum (FIFO), o atendimento é priorizado pela gravidade clínica, mapeada em cores:
* **Vermelho** (Emergência) - Peso 1
* **Laranja** (Muito Urgente) - Peso 2
* **Amarelo** (Urgente) - Peso 3
* **Verde** (Pouco Urgente) - Peso 4
* **Azul** (Não Urgente) - Peso 5

> **Critério de Desempate:** Caso dois pacientes possuam a mesma cor, o algoritmo utiliza o *timestamp* (hora de chegada) para garantir que quem chegou primeiro seja atendido antes dentro daquela categoria.