from mcp import tool
from database.db_manager import guardar_propiedad, guardar_precio_historico
from datetime import datetime

# Para scrapping
import requests
from bs4 import BeautifulSoup

# === OPCIÓN A: API IDEALISTA (ESQUELETO) ===
# def obtener_propiedades_api(ciudad, habitaciones, max_precio):
#     url = "https://api.idealista.com/3.5/es/search"
#     headers = {
#         "Authorization": "Bearer TU_TOKEN_AQUI"
#     }
#     params = {
#         "location": ciudad,
#         "propertyType": "homes",
#         "operation": "sale",
#         "minRooms": habitaciones,
#         "maxPrice": max_precio
#     }
#     response = requests.get(url, headers=headers, params=params)
#     data = response.json()
#     propiedades = []
#     for item in data.get("elementList", []):
#         propiedades.append({
#             "id": item["propertyCode"],
#             "titulo": item["title"],
#             "descripcion": item.get("description", ""),
#             "direccion": item.get("address", ""),
#             "zona": item.get("neighborhood", ""),
#             "ciudad": ciudad,
#             "precio": item["price"],
#             "m2": item.get("size", 0),
#             "habitaciones": item.get("rooms", 0),
#             "banos": item.get("bathrooms", 0),
#             "fecha_extraccion": datetime.utcnow().isoformat(),
#             "fuente": "idealista_api",
#             "url": item.get("url", ""),
#             "last_seen_at": datetime.utcnow().isoformat()
#         })
#     return propiedades

# === OPCIÓN B: SCRAPER SIMPLIFICADO ===
def obtener_propiedades_scraper(ciudad, habitaciones, max_precio):
    """
    Scraper simplificado de Idealista (requiere ajustar según estructura real del HTML).
    """
    url = f"https://www.idealista.com/venta-viviendas/{ciudad.lower()}/"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    
    propiedades = []
    resultados = soup.select(".item-info-container")[:5]  # Limitamos a 5 resultados para test
    
    for i, div in enumerate(resultados):
        titulo = div.select_one(".item-link").get_text(strip=True) if div.select_one(".item-link") else "Sin título"
        precio = div.select_one(".item-price").get_text(strip=True) if div.select_one(".item-price") else "0"
        precio = int("".join(filter(str.isdigit, precio)))
        
        propiedades.append({
            "id": f"{ciudad.lower()}_{i}",
            "titulo": titulo,
            "descripcion": "No disponible vía scraper",
            "direccion": "No disponible",
            "zona": "No disponible",
            "ciudad": ciudad,
            "precio": precio,
            "m2": 0,
            "habitaciones": habitaciones,
            "banos": 0,
            "fecha_extraccion": datetime.utcnow().isoformat(),
            "fuente": "idealista_scraper",
            "url": "https://www.idealista.com",
            "last_seen_at": datetime.utcnow().isoformat()
        })
    
    return propiedades


@tool()
async def buscar_propiedades_idealista(ciudad: str, habitaciones: int = 2, max_precio: int = 300000) -> str:
    """
    Tool MCP que obtiene propiedades desde Idealista (scraper por defecto).
    """

    # propiedades = obtener_propiedades_api(ciudad, habitaciones, max_precio)
    propiedades = obtener_propiedades_scraper(ciudad, habitaciones, max_precio)

    for propiedad in propiedades:
        guardar_propiedad(propiedad)
        guardar_precio_historico(
            propiedad_id=propiedad["id"],
            precio=propiedad["precio"],
            timestamp=propiedad["fecha_extraccion"],
            fuente=propiedad["fuente"]
        )
    
    return f"{len(propiedades)} propiedades guardadas desde Idealista (scraper)"
