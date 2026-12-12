from google import genai
from dotenv import load_dotenv
load_dotenv()
from google.genai import types
from vendas import produtos_mais_vendidos, faturamento_por_mes, vendas_do_produto, vendas_por_periodo

client = genai.Client()  # lê a GEMINI_API_KEY

config = types.GenerateContentConfig(
        system_instruction="Você é um assistente de vendas. Responda em português. Para dados da loja, use somente as ferramentas e, se não houver a informação, diga que não tem. Outros assuntos você pode responder normalmente. Os dados de vendas são de 2026.",
    tools=[produtos_mais_vendidos, faturamento_por_mes, vendas_do_produto, vendas_por_periodo],
)

chat = client.chats.create(model="gemini-3.1-flash-lite", config=config)

while True:
    pergunta = input("\nVocê: ").strip()
    if pergunta == "sair":
        break
    if not pergunta:
        continue
    try:
        resposta = chat.send_message(pergunta)
        print("Agente:", resposta.text)
    except Exception as erro:
        print("Deu erro:", erro)
