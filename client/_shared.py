"""Общие объекты: LLM и MCP клиент."""

from langchain_deepseek import ChatDeepSeek
from langchain_mcp_adapters.client import MultiServerMCPClient
from client.settings import settings

llm = ChatDeepSeek(
    model_name="deepseek/deepseek-v4.1-flash",
    api_key=settings.DEEPSEEK_API_KEY.get_secret_value(),
    base_url="https://api.proxyapi.ru/v1",
)

client = MultiServerMCPClient(
    {
        "todo": {
            "transport": "streamable-http",
            "url": "http://localhost:8000/mcp",
        }
    }
)