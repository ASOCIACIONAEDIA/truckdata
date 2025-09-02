import re

def limpiar_texto(texto: str) -> str:
    texto = re.sub(r'\s+', ' ', texto)
    return texto.strip()

def fragmentar_semanticamente(texto: str, max_len: int = 300) -> list:
    """
    Fragmenta un texto en chunks semánticos de longitud controlada.

    Args:
        texto (str): Texto original a fragmentar.
        max_len (int): Cantidad máxima de caracteres por chunk.

    Returns:
        list[str]: Lista de fragmentos.
    """
    texto = limpiar_texto(texto)
    oraciones = re.split(r'(?<=[.!?]) +', texto)

    chunks = []
    chunk = ""

    for oracion in oraciones:
        if len(chunk) + len(oracion) <= max_len:
            chunk += oracion + " "
        else:
            chunks.append(chunk.strip())
            chunk = oracion + " "

    if chunk:
        chunks.append(chunk.strip())

    return chunks
