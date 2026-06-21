from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

async def client_func():
    client = MultiServerMCPClient(
    {
        "gmail": {
        # "command": "python",
        # "args": ["main.py"],
        "url":"http://localhost:8001/mcp",
        "transport":"streamable_http",
        "headers": {
                "Authorization": "Bearer",
                "X-Custom-Header": "custom-value"
            },
        }
    
    }
    )


    tools = await client.get_tools()
    # print(tools[0])

    result = await tools[1].ainvoke({
       "data":{
        "to": ["samuvel@wizzgeeks.com"],
        "subject":"simple",
        "message":"Hi , this is samuvel raja",
        # "message_id": "Hello from MCP",
        # "user_id":"jajaa"
        # "query":"newer_than:7d"
        # "thread_id":"19ecf0d5c51976ad"
        }
    })
    if result:
     print(result[0].get("text",""))


asyncio.run(client_func())