import os
import gradio as gr
from google import genai
from dotenv import load_dotenv
from google.genai import types
from rag_utils import RAGEngine 

load_dotenv()

client = genai.Client()

with open ("geriCare.md", 'r', encoding='utf-8') as f:
    system_instructions = f.read()

chat = client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
    system_instruction=system_instructions,
    temperature=1.7,
    top_p=0.9,
    top_k=50,
    )
)

def gerar_resposta(user_message, chat_history):
    try:
        response = chat.send_message(user_message)
        return response.text
    except Exception as e:
        return f"Erro ao gerar resposta: {str(e)}"


demo = gr.ChatInterface(
    fn=gerar_resposta,
    title="geriCare - Assistente de atendimento para idosos",
    description="Versão de teste do Jarbas, um assistente de pesquisa baseado em IA. Faça perguntas e obtenha respostas detalhadas sobre diversos tópicos.",
)

if __name__ == "__main__":
    demo.launch(share=True)

#teste#