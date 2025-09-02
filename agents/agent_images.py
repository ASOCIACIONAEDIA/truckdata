import os
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from anthropic import Anthropic

# Setup de Claude
os.environ["ANTHROPIC_API_KEY"] = "TU_API_KEY_DE_CLAUDE"
client = Anthropic()

MCP_SCRIPT_PATH = "mcp_server.py"

async def procesar_consulta_imagenes(user_query: str) -> str:
    """
    Recibe una consulta del usuario sobre imágenes y decide,
    usando Claude, si ejecutar una herramienta (tool) vía MCP.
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
Sos un agente especializado en procesamiento de imágenes y conectado a herramientas vía MCP.

Si necesitás usar una herramienta, respondé exclusivamente con:
{
  "tool": "nombre_tool",
  "arguments": {
    "arg1": "valor",
    "arg2": "valor"
  }
}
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
