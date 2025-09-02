import os
from chromadb import Client
from chromadb.config import Settings
from openai import OpenAI
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

CHROMA_PATH = "zonify/vector_store"
COLLECTION_NAME = "propiedades"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
assert OPENAI_API_KEY, "Falta la API key de OpenAI"

# Inicializar cliente de OpenAI y ChromaDB
client_openai = OpenAI(api_key=OPENAI_API_KEY)
client_chroma = Client(Settings(persist_directory=CHROMA_PATH))
collection = client_chroma.get_or_create_collection(name=COLLECTION_NAME)

def obtener_embedding(texto: str) -> list[float]:
    response = client_openai.embeddings.create(
        input=texto,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding

def buscar_similares(texto_consulta: str, top_k: int = 5):
    embedding = obtener_embedding(texto_consulta)
    resultados = collection.query(
        query_embeddings=[embedding],
        n_results=top_k
    )
    return resultados
