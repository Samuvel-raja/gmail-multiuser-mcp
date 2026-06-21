from langchain_google_community import GmailToolkit
from langchain_google_community.gmail.utils import build_gmail_service
import os

from google.oauth2.credentials import Credentials
from core.exceptions import TokenNotFoundError
from helper.common import Common


def get_gmail_tools():
    auth_token = Common.get_header_authorization()
    user_data = Common.get_user(auth_token)

    print("user_data", user_data)
    print("auth_token", auth_token)

    if user_data is None:
        raise TokenNotFoundError("USER_DATA_ERROR","USER_DATA Not found")
    if user_data.get("access_token") is None:
        raise TokenNotFoundError("ACCESS_TOKEN ERROR","ACCESS_TOKEN Not found")
    if user_data.get("refresh_token") is None:
        raise TokenNotFoundError("REFRESH_TOKEN ERROR","REFRESH_TOKEN Not found")

    access_token = user_data.get("access_token")
    refresh_token = user_data.get("refresh_token")
    try:
        creds = Credentials(
        token=access_token,
        refresh_token=refresh_token,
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


