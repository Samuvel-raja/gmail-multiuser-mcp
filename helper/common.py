
from pydantic import BaseModel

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