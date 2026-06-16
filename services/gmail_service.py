from langchain_google_community import GmailToolkit
from langchain_google_community.gmail.utils import build_gmail_service
import os

from google.oauth2.credentials import Credentials


def get_gmail_tools(ACCESS_TOKEN,REFRESH_TOKEN):
    creds = Credentials(
    token=ACCESS_TOKEN,
    refresh_token=REFRESH_TOKEN,
    token_uri="https://oauth2.googleapis.com/token",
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
