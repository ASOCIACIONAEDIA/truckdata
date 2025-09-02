from rag_stack.hyde_generator import generar_documento_hyde
from rag_stack.vector_searcher import buscar_similares

def obtener_contexto_para_consulta(consulta_usuario: str, top_k: int = 5) -> list[str]:
    """
    Orquestador RAG: genera contexto relevante para una consulta del usuario.

    1. Usa HyDE para generar una respuesta ideal.
    2. Vectoriza esa respuesta.
    3. Busca en el vector store documentos similares.

    Args:
        consulta_usuario (str): Pregunta original.
        top_k (int): Cantidad de resultados deseados.

    Returns:
        list[str]: Documentos más relevantes.
    """
    documento_hipotetico = generar_documento_hyde(consulta_usuario)
    resultados = buscar_similares(documento_hipotetico, top_k=top_k)
    documentos = resultados.get("documents", [[]])[0]
    return documentos