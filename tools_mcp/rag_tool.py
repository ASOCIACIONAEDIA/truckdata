from mcp import tool
from rag_stack.rag_retriever import obtener_contexto_para_consulta

@tool()
async def consultar_contexto_rag(consulta: str) -> list[str]:
    """
    Tool MCP para recuperar contexto semántico usando el pipeline RAG híbrido.
    Internamente utiliza HyDE, embeddings y búsqueda semántica.

    Args:
        consulta (str): Pregunta del usuario.

    Returns:
        list[str]: Fragmentos/documentos relevantes encontrados en ChromaDB.
    """
    return obtener_contexto_para_consulta(consulta)
