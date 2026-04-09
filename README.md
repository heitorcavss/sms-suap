🎓 SUAP - Sistema de Gestão Escolar
O SUAP é um sistema de gerenciamento de alunos desenvolvido em Python. O projeto foi criado focado na prática de CRUD (Criação, Consulta, Atualização e Deleção) e na organização de lógica de programação para manipulação de dados em memória.

🚀 O que o programa faz?
O sistema permite gerenciar o ciclo de vida dos dados de um aluno através de um menu interativo:

Cadastrar Aluno: Registra nome, curso e notas (N1 e N2), gerando uma matrícula automática.

Listar Alunos (com Filtros): * Exibe todos os cadastros em formato de tabela.

Filtra por curso ou por nome específico.

Mostra apenas alunos Aprovados ou Reprovados (com cálculo de média em tempo real).

Atualizar Aluno: Permite editar informações de um aluno já cadastrado buscando pela matrícula.

Remover Aluno: Exclui registros do sistema.

🛠️ Tecnologias Utilizadas
Python 3.x: Linguagem principal.

Modularização: Código dividido entre main.py e func.py para melhor organização.

Estruturas de Dados: Uso de listas e dicionários para armazenamento dos dados.

F-Strings & Formatação: Uso de alinhamento de texto para garantir que a tabela de alunos fique organizada no terminal.

📁 Estrutura do Projeto
Plaintext
├── main.py    # Loop principal e chamadas do menu
└── func.py    # Lógica das funções, filtros e manipulação da lista

OBS:
Este projeto foi desenvolvido como parte de um estudo prático de transição de linguagens (C/Java para Python), focando em legibilidade de código e tratamento de exceções com try/except.
