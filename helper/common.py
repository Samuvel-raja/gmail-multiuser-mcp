
from pydantic import BaseModel
from fastmcp.server.dependencies import get_http_headers
import httpx
import os


class Common:
    @staticmethod
    def get_formatted_payload(data):
        payload = {
            "to":data.to,
            "subject":data.subject,
            "message":data.message
        }
        return payload
    
    @staticmethod
    def get_dumped_data(data):
       payload = data.model_dump()
       return payload
    
    @staticmethod
    def get_header_authorization():
        headers=get_http_headers(include_all=True)
        auth = headers.get("authorization")
        if auth is None:
            return None
        auth_token = auth.split(" ")[1]
        return auth_token
    
    @staticmethod
    def get_user(auth_token: str):
        headers = {
            "Authorization": auth_token,
            "Content-Type": "application/json",
        }
        print(os.getenv("BASE_URL"),"base url")
        print(auth_token,"auth token")
        with httpx.Client() as client:
            response = client.get(
                os.getenv("BASE_URL") + "user",
                headers=headers
            )
            print(response,"response")
            if response.status_code != 200:
                return None
            return response.json()