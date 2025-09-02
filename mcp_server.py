from mcp import Server
import tools_mcp.idealista_scraper_tool
import tools_mcp.image_downloader_tool
import tools_mcp.predictor_tool
import tools_mcp.rag_tool

if __name__ == "__main__":
    server = Server(name="zonify-mcp-server")
    server.run()

