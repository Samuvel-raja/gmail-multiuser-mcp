from langchain_google_community import GmailToolkit
from langchain_google_community.gmail.utils import build_gmail_service
import os

from google.oauth2.credentials import Credentials
from core.exceptions import TokenNotFoundError


def get_gmail_tools(ACCESS_TOKEN,REFRESH_TOKEN):
    if ACCESS_TOKEN is None:
        raise TokenNotFoundError("ACCESS_TOKEN ERROR","ACCESS_TOKEN expired or invalid")
    try:
        creds = Credentials(
        token=os.getenv("ACCESS_TOKEN"),
        refresh_token=os.getenv("REFRESH_TOKEN"),
        token_uri=os.getenv("GOOGLE_TOKEN_URI"),
        client_id=os.getenv("GOOGLE_CLIENT_ID"),
        client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
        scopes=["email", 
                "openid", 
                "profile",
                "https://www.googleapis.com/auth/gmail.readonly", 
                "https://www.googleapis.com/auth/gmail.send",
                "https://www.googleapis.com/auth/gmail.modify"])
        api_resource = build_gmail_service(credentials=creds)
        toolkit = GmailToolkit(api_resource=api_resource)

        tools = {tool.name:tool for tool in toolkit.get_tools()}
        return tools
    except Exception as e:
        raise TokenNotFoundError("CREDENTIALS_ERROR OR GMAIL TOOLKIT ERROR","Unable to get tools from Gmail toolkit :{e}") from e


