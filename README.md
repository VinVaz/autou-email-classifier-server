# 📧 Email Classifier — Backend (FastAPI)

Backend responsável por classificar emails e sugerir respostas automáticas utilizando IA.  
Projeto desenvolvido como parte de um desafio técnico para automatizar o processamento de emails recebidos por uma grande empresa do setor financeiro.

---

## 📌 Objetivo

A API backend:

- Recebe texto ou arquivo de email (`.txt` ou `.pdf`)
- Processa o conteúdo
- Classifica o email como:
  - **Produtivo**
  - **Improdutivo**
- Gera uma resposta automática sugerida
- Entrega tudo via endpoints REST e interface HTML simples

---

## 🧠 Tecnologias

- Python **3.11+**
- FastAPI
- Uvicorn
- Jinja2
- Pydantic
- OpenAI API (ou outro provedor de IA)
- Parsing de PDF e texto

---

## 📂 Estrutura do Projeto

````text
app/
├── main.py
├── controllers/
│   ├── api/
│   │   └── analyze_controller.py
│   └── pages/
│       └── page_controller.py
├── services/
│   └── analyze_service.py
├── utils/
│   └── formatting.py
├── models/
│   └── dto.py
├── templates/
│   └── index.jinja
├── static/
│   └── ...
core/
├── config.py
├── lifespan.py
scripts/
└── tree.py
requirements.txt
render.yaml
README.md```
Arquitetura modular inspirada em MVC:

controllers → rotas da API e páginas

services → regras de negócio

utils → funções auxiliares

templates → HTML renderizado

core → configuração e inicialização

⚙️ Requisitos
Python 3.11+

````
