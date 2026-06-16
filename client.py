from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

async def client_func():
    client = MultiServerMCPClient(
    {
        "gmail": {
        "command": "python",
        "args": ["main.py"],
        "transport":"stdio"
        }
    
    }
    )


    tools = await client.get_tools()
    print(tools[0])

    result = await tools[2].ainvoke({"message_id":"19ecb082462a784a"})
    if result:
     print(result[0].get("text",""))


asyncio.run(client_func())