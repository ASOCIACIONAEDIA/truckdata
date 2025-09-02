import os
import requests
from mcp import tool
from database.db_manager import guardar_imagen

def descargar_y_guardar_imagenes(propiedad_id: str, urls: list) -> int:
    """
    Descarga y guarda imágenes para una propiedad en un directorio específico.
    Guarda metadatos en la base de datos.

    Args:
        propiedad_id (str): ID único de la propiedad.
        urls (list): Lista de URLs de imágenes.

    Returns:
        int: Cantidad de imágenes descargadas exitosamente.
    """
    folder = os.path.join("zonify_data", "imagenes", propiedad_id)
    os.makedirs(folder, exist_ok=True)

    exitosas = 0
    for i, url in enumerate(urls):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            nombre_archivo = f"imagen_{i+1}.jpg"
            ruta_local = os.path.join(folder, nombre_archivo)

            with open(ruta_local, 'wb') as f:
                f.write(response.content)

            guardar_imagen(
                propiedad_id=propiedad_id,
                url_imagen=url,
                ruta_local=ruta_local
            )
            exitosas += 1
        except Exception as e:
            print(f"Error descargando imagen {url}: {str(e)}")

    return exitosas

@tool()
async def descargar_imagenes_propiedad(propiedad_id: str, urls: list) -> str:
    """
    Tool MCP para exponer la descarga de imágenes al agente.

    Args:
        propiedad_id (str): ID único de la propiedad.
        urls (list): Lista de URLs de imágenes.

    Returns:
        str: Resultado de la descarga.
    """
    exitosas = descargar_y_guardar_imagenes(propiedad_id, urls)
    return f"{exitosas}/{len(urls)} imágenes descargadas para propiedad {propiedad_id}"
