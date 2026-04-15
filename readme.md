# Desafio: API Bancária Assíncrona com FastAPI 🚀

Este projeto é uma API RESTful assíncrona desenvolvida com **FastAPI** para gerenciar operações bancárias de depósitos e saques, vinculadas a contas correntes.

## 🎯 Objetivos e Funcionalidades
- **Cadastro de Usuários:** Criação de contas correntes com senhas criptografadas (Bcrypt).
- **Autenticação com JWT:** Proteção de rotas garantindo que apenas usuários logados realizem transações.
- **Transações Financeiras:** Operações de Depósito e Saque com validação de saldo e impedimento de valores negativos.
- **Extrato:** Consulta de todas as transações realizadas pela conta, ordenadas por data.

## 🛠️ Tecnologias Utilizadas
- **Python 3.10+**
- **FastAPI** (Framework web moderno e rápido)
- **SQLAlchemy + aiosqlite** (ORM e driver assíncrono para SQLite)
- **Pydantic** (Validação de dados)
- **Passlib & Python-Jose** (Segurança e tokens JWT)

## 📁 Estrutura do Projeto (Padrão MVC/Modular)
O projeto está dividido em módulos para facilitar a manutenção:
- `database.py`: Conexão com o banco de dados.
- `models.py`: Modelagem das tabelas do banco.
- `schemas.py`: Schemas de validação de entrada/saída.
- `security.py`: Lógica de autenticação.
- `routers/`: Separação das rotas (Auth e Transações).
- `main.py`: Arquivo principal da aplicação.

## 🚀 Como executar o projeto localmente

1. Clone o repositório:
```bash
git clone [https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git](https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git)