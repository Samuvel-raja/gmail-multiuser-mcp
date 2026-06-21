from dotenv import load_dotenv
load_dotenv()
import os

from fastmcp import FastMCP
from services.gmail_service import get_gmail_tools
from pydantic import BaseModel,EmailStr
from helper.common import Common
from core.exceptions import GmailToolError,ToolNotFoundError
from fastmcp.server.dependencies import get_http_headers
from fastmcp.dependencies import CurrentHeaders


common =Common()

tools = get_gmail_tools(os.getenv("ACCESS_TOKEN"),os.getenv("REFRESH_TOKEN"))

mcp = FastMCP()

class EmailInput(BaseModel):
   to:list[EmailStr]
   subject:str
   message:str
   user_id:str

class SearchEmailInput(BaseModel):
     query:str

class GetEmailInput(BaseModel):
     message_id:str

class GetGmailThread(BaseModel):
     thread_id:str

@mcp.tool()
def create_gmail_draft(data:EmailInput):
    tool = tools.get("create_gmail_draft")
    if not tool:
        raise ToolNotFoundError("create_gmail_draft")
    try:
        payload = common.get_formatted_payload(data)
        user_id = data.user_id
        result = tool.invoke(payload)
        return result
    except Exception as e:
        raise GmailToolError("CREATE DRAFT FAILED",f"Email draft failed {e}") from e


@mcp.tool()
def send_gmail_msg(data:EmailInput):
    tool = tools.get("send_gmail_message")
    if not tool:
        raise ToolNotFoundError("send_gmail_message")
    try:
        payload = common.get_formatted_payload(data)
        result = tool.invoke(payload)
        return result
    except Exception as e:
        raise GmailToolError("SEND GMAIL MESSAGE",f"Send Message Failed : {e}") from e
  
  

@mcp.tool()
def get_gmail_message(data:GetEmailInput):
    tool = tools.get("get_gmail_message")
    if not tool:
        raise ToolNotFoundError("get_gmail_message")
    try:
        message_id = common.get_dumped_data(data)
        result = tool.invoke(message_id)
        return result
    except Exception as e:
        raise GmailToolError("GET GMAIL FAILED",f"Get Message Failed for message_id {message_id} : {e}") from e
   

   
@mcp.tool()
def search_gmail(data:SearchEmailInput):
    tool = tools.get("search_gmail")
    if not tool:
        raise ToolNotFoundError("search_gmail")
    try:
        query = common.get_dumped_data(data)
        result = tool.invoke(query)
        return result
    except Exception as e:
        raise GmailToolError("SEATCH GMAIL FAILED",f"Seach Message Failed for query {query} : {e}") from e



@mcp.tool()
def get_gmail_thread(data:GetGmailThread):
    auth_token = common.get_header_authorization()
    tool = tools.get("get_gmail_thread")
    if not tool:
        raise ToolNotFoundError("get_gmail_thread")
    try:
        thread_id = common.get_dumped_data(data)
        result = tool.invoke(thread_id)
        return result
    except Exception as e:
        raise GmailToolError("GET GMAIL THREAD FAILED",f"Get Thread Failed for thread_id {thread_id} : {e}") from e



if __name__ == "__main__":
    mcp.run( transport="http",
        host="0.0.0.0",
        port=8001)
