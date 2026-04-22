Sistema de Triagem Hospitalar - URI Erechim
Este projeto foi desenvolvido como parte do Projeto Integrador III do curso de Ciência da Computação. O objetivo é simular um sistema de triagem de prontos-socorros utilizando o Protocolo de Manchester e a estrutura de dados Min-Heap.

Tecnologias Utilizadas
Linguagem: Python

Framework Web: Flask

Banco de Dados: SQLite (com SQLAlchemy)

Estrutura de Dados: Min-Heap (Implementação Manual)

O Algoritmo
O coração do sistema é uma Fila de Prioridade baseada em uma Min-Heap.

Protocolo de Manchester
Diferente de uma fila comum (FIFO), o atendimento é priorizado pela gravidade clínica, mapeada em cores:

Vermelho (Emergência) - Peso 1

Laranja (Muito Urgente) - Peso 2

Amarelo (Urgente) - Peso 3

Verde (Pouco Urgente) - Peso 4

Azul (Não Urgente) - Peso 5

Critério de Desempate: Caso dois pacientes possuam a mesma cor, o algoritmo utiliza o timestamp (hora de chegada) para garantir que quem chegou primeiro seja atendido antes dentro daquela categoria.

Estrutura do Projeto
app.py: Servidor Flask e rotas da aplicação.

min_heap.py: Implementação manual da estrutura de dados Min-Heap.

protocolo_manchester.py: Lógica de negócio que converte cores em prioridades e gerencia os objetos de pacientes.

hospital.db: Banco de dados SQLite para persistência dos cadastros.

Integração: Min-Heap + Protocolo de ManchesterA grande sacada deste projeto é como a estrutura de dados reflete a realidade hospitalar. No código, realizamos uma abstração onde:Prioridade Numérica: O algoritmo Min-Heap busca sempre o "menor valor" no topo. Por isso, mapeamos o Vermelho como 1 e o Azul como 5. Assim, o paciente em estado crítico "flutua" naturalmente para a primeira posição da fila.

Estabilidade e Justiça (FIFO): Um problema comum em filas de prioridade é a "fome" (starvation), onde pacientes menos urgentes nunca são atendidos. No nosso sistema, cada paciente recebe um timestamp (marcador de tempo de chegada). O algoritmo compara primeiro a cor. Se houver empate, ele compara o tempo. Isso garante que, entre dois pacientes "Amarelos", o que chegou primeiro será o próximo da lista.

Complexidade Assintótica (O): Para a banca de Programação, é importante destacar a eficiência:
- Inserção de Paciente: O(\log n), extremamente rápido mesmo com centenas de pessoas
- Chamada do Próximo (Remoção da Raiz): O(\log n), o sistema reorganiza a árvore instantaneamente após o atendimento.