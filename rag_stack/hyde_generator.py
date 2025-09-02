import os
from anthropic import Anthropic
from dotenv import load_dotenv

# Cargar API key desde archivo .env
load_dotenv()
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
assert ANTHROPIC_API_KEY, "Falta la API key de Claude (Anthropic)"

# Inicializar cliente de Claude
client = Anthropic(api_key=ANTHROPIC_API_KEY)

def generar_documento_hyde(consulta_usuario: str) -> str:
    """
    Genera un documento hipotético que represente la mejor respuesta posible.
    Este documento será vectorizado para recuperar información similar desde el vector store (HyDE).

    Args:
        consulta_usuario (str): Pregunta realizada por el usuario.

    Returns:
        str: Texto hipotético generado por Claude.
    """
    prompt = f"""
A continuación recibirás una consulta de un usuario. Tu tarea es generar un documento hipotético que represente la mejor respuesta posible.

Este documento será utilizado para buscar información relevante en una base vectorial (HyDE).

Consulta: {consulta_usuario}

Respuesta ideal:
"""

    response = client.messages.create(
        model="claude-3-5-sonnet-20240620",
        max_tokens=1000,
        temperature=0.2,
        system="Sos un generador de contexto para búsquedas RAG (HyDE)",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text.strip()

