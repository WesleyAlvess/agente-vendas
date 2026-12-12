from dotenv import load_dotenv
from fastapi import FastAPI
from google import genai
from google.genai import types
from pydantic import BaseModel
from vendas import produtos_mais_vendidos, faturamento_por_mes, vendas_do_produto, vendas_por_periodo

load_dotenv()
client = genai.Client()
app = FastAPI()

config = types.GenerateContentConfig(
    system_instruction="Você é um assistente de vendas. Responda em português. Para dados da loja, use somente as ferramentas e, se não houver a informação, diga que não tem. Os dados de vendas são de 2026.",
    tools=[produtos_mais_vendidos, faturamento_por_mes, vendas_do_produto, vendas_por_periodo],
)

class Pergunta(BaseModel):
    texto: str

@app.post("/perguntar")
def perguntar(pergunta: Pergunta):
    resposta = client.models.generate_content(
        model="gemini-3.1-flash-lite", contents=pergunta.texto, config=config
    )
    return {"resposta": resposta.text}
