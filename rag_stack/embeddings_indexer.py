import os
import sqlite3
from chromadb import Client
from chromadb.config import Settings
from openai import OpenAI
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

DB_PATH = "zonify/database/zonify.db"
CHROMA_PATH = "zonify/vector_store"
COLLECTION_NAME = "propiedades"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
assert OPENAI_API_KEY, "Falta la API key de OpenAI"

# Inicializar clientes
client_openai = OpenAI(api_key=OPENAI_API_KEY)
client_chroma = Client(Settings(persist_directory=CHROMA_PATH))
collection = client_chroma.get_or_create_collection(name=COLLECTION_NAME)

def obtener_embedding(texto: str) -> list[float]:
    response = client_openai.embeddings.create(
        input=texto,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding

def indexar_propiedades():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, descripcion FROM propiedades")
    propiedades = cursor.fetchall()

    for prop_id, descripcion in propiedades:
        try:
            emb = obtener_embedding(descripcion)
            collection.add(
                documents=[descripcion],
                metadatas=[{"id_propiedad": prop_id}],
                ids=[prop_id],
                embeddings=[emb]
            )
        except Exception as e:
            print(f"❌ Error al indexar propiedad {prop_id}: {e}")

    conn.close()
    print("✅ Indexación completa en ChromaDB")
