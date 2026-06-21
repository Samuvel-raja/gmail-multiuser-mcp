
from pydantic import BaseModel
from fastmcp.server.dependencies import get_http_headers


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
        auth_token = auth.split(" ")[1]
        return auth_token
    
    # @staticmethod
    # def get_message_id(data):
    #     payload = data.message_id
    #     return payload
    
    # @staticmethod
    # def get_query(data):
    #     payload = data.query
    #     return payload
    
    # @staticmethod
    # def