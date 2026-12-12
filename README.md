# Agente de Vendas com IA

Agente que responde perguntas sobre vendas em português.
Exemplo: "quanto vendi em novembro?"

## Como funciona
React → FastAPI → Gemini escolhe a função → pandas lê o CSV

## Tecnologias
Python, FastAPI, pandas, Gemini, React e Vite

## Como rodar

Crie um arquivo `.env` com `GEMINI_API_KEY=sua-chave`.

### API
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
fastapi dev api.py
```

### Tela (em outro terminal)
```bash
cd frontend/tela
npm install
npm run dev
```

## Próximos passos
- Histórico por usuário no MongoDB
- Testes das respostas
