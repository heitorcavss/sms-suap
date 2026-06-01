# 🎓 SUAP — Sistema de Gestão Escolar

> Sistema de gerenciamento de alunos desenvolvido em Python, com foco em CRUD completo, cálculo de média e filtros dinâmicos via menu interativo no terminal.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-success)

---

## 📌 Sobre o projeto

O SUAP é uma aplicação de console que simula o ciclo de vida dos dados de um aluno em um sistema acadêmico. O projeto foi desenvolvido como estudo prático de transição de linguagens (C/Java → Python), com foco em legibilidade de código, modularização e tratamento de exceções com `try/except`.

---

## ✨ Funcionalidades

- **Cadastrar aluno** — registra nome, curso e notas (N1 e N2), gerando matrícula automática
- **Listar alunos** — exibe todos os registros em tabela formatada no terminal
- **Filtrar por curso ou nome** — busca específica dentro da lista
- **Filtrar por situação** — exibe apenas alunos Aprovados ou Reprovados (média calculada em tempo real)
- **Atualizar aluno** — edita informações buscando pela matrícula
- **Remover aluno** — exclui registros do sistema

---

## 🛠️ Tecnologias

| Tecnologia | Função |
|---|---|
| Python 3.x | Linguagem principal |
| Listas e dicionários | Estrutura de dados em memória |
| F-strings e formatação | Alinhamento de tabelas no terminal |
| `try/except` | Tratamento de erros de entrada |

---

## 📁 Estrutura do projeto

```
sms-suap/
├── main.py    # Loop principal e menu interativo
└── func.py    # Lógica de CRUD, filtros e cálculo de médias
```

---

## 🚀 Como rodar

```bash
# 1. Clone o repositório
git clone https://github.com/heitorcavss/sms-suap.git
cd sms-suap

# 2. Execute
python main.py
```

Nenhuma dependência externa — só Python 3.x padrão.

---

## 🖥️ Exemplo de uso

```
==== SUAP - Sistema de Gestão Escolar ====

1. Cadastrar aluno
2. Listar alunos
3. Atualizar aluno
4. Remover aluno
0. Sair

Escolha uma opção: 1

Nome: João Silva
Curso: Engenharia de Software
Nota N1: 7.5
Nota N2: 8.0

✅ Aluno cadastrado! Matrícula: 2026001
```

---

## 📚 Aprendizados

Este projeto marca a transição prática de C/Java para Python como stack principal. Os principais conceitos aplicados foram:

- Organização do código em módulos (`main.py` + `func.py`)
- Manipulação de listas e dicionários para simular persistência em memória
- Cálculo de médias e lógica de aprovação/reprovação
- Formatação de saída no terminal com f-strings e alinhamento de colunas

---

## 👤 Autor

**Heitor Cabral** — Estudante de Engenharia de Software @ IFG · Backend / AI / IoT
🔗 [LinkedIn](https://www.linkedin.com/in/heitorfgfc/) · 💻 [GitHub](https://github.com/heitorcavss)
