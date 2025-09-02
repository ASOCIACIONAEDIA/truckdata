
import os
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from anthropic import Anthropic

# Configuración del cliente de Claude
os.environ['ANTHROPIC_API_KEY'] = 'TU_API_KEY_DE_CLAUDE'
client = Anthropic()

# Ruta al script del servidor MCP
MCP_SCRIPT_PATH = "mcp_server.py"

async def procesar_consulta_general(user_query: str) -> str:
    """
    Orquestador central que procesa una consulta, determina qué herramienta usar,
    y ejecuta la acción necesaria vía MCP.
    """
    server_params = StdioServerParameters(
        command="python",
        args=[MCP_SCRIPT_PATH],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            messages = [{"role": "user", "content": user_query}]
            system_prompt = """
Sos un orquestador de herramientas conectadas a un sistema inteligente mediante MCP.

Tu trabajo es analizar la consulta y, si corresponde, invocar alguna herramienta (tool) disponible.

Respondé estrictamente en este formato si usás una tool:

{
  "tool": "nombre_tool",
  "arguments": {
    "arg1": "valor1",
    "arg2": "valor2"
  }
}

Si no necesitás herramientas, respondé normalmente.
"""

            response = client.messages.create(
                model="claude-3-5-sonnet-20240620",
                max_tokens=4000,
                system=system_prompt,
                messages=messages
            )

            content = response.content[0].text

            try:
                tool_call = json.loads(content)
                tool_name = tool_call["tool"]
                arguments = tool_call["arguments"]

                result = await session.call_tool(tool_name, arguments)
                return str(result)

            except Exception:
                return content
