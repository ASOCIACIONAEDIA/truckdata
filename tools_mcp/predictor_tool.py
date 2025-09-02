from mcp import tool
from tools_mcp.predictor_model import predecir_cluster, predecir_precio

@tool()
async def predecir_zona_y_precio(m2: int, habitaciones: int, banos: int, zona: str = "") -> str:
    """
    Tool MCP que predice el cluster (zona similar) y precio estimado de una propiedad.

    Args:
        m2 (int): Metros cuadrados.
        habitaciones (int): Número de habitaciones.
        banos (int): Número de baños.
        zona (str): Nombre opcional de la zona.

    Returns:
        str: Resumen con predicción de zona (cluster) y precio estimado.
    """
    cluster = predecir_cluster(m2, habitaciones, banos, zona)
    precio_estimado = predecir_precio(m2, habitaciones, banos, zona)

    return (
        f"La propiedad pertenece al cluster de zona #{cluster}.\n"
        f"Precio estimado: {precio_estimado:.2f} €."
    )