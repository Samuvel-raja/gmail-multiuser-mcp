from dotenv import load_dotenv
load_dotenv()
import os

from fastmcp import FastMCP

from services.gmail_service import get_gmail_tools



tools = get_gmail_tools(os.get("ACCESS_TOKEN"),os.get("REFRESH_TOKEN"))
mcp = FastMCP()

print(tools)


@mcp.tool()
def create_gmail_draft():
    try:
        tool = tools.get("create_gmail_draft")
        result = tool.invoke({
        "to": ["samuvel@wizzgeeks.com"],
        "subject":"simple",
        "message": "Hello from MCP"
        })
        return result
    except Exception as e:
        return {
            "message":f"Create Draft failed:  {e}"
        }


@mcp.tool()
def send_gmail_msg():
  try:
    tool = tools.get("send_gmail_message")
    result = tool.invoke({
    "to": ["samuvel@wizzgeeks.com"],
    "subject":"simple",
    "message": "Hello from MCP"
    })
    return result
  except Exception as e:
     return {
        "message":f"Send Failed failed:  {e}"
     }
  
  

@mcp.tool()
def get_gmail_message(message_id:str):
   try:
      tool = tools.get("get_gmail_message")
      result = tool.invoke({"message_id":message_id})
      return result
   except Exception as e:
      return {
            "message": f"Failed to get message: {e}"
      }
   
@mcp.tool()
def search_gmail():
   try:
    tool = tools.get("search_gmail")
    result = tool.invoke({"query":"newer_than:1d"})
    return result
   except Exception as e:
      return {
         "message":f"Failed to search {e}"
      }


@mcp.tool()
def get_gmail_thread():
   pass

@mcp.tool()
def health():
    return "welcome"

if __name__ == "__main__":
    mcp.run(transport="stdio")
