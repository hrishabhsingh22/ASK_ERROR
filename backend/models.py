from pydantic import BaseModel

class ErrorRequest(BaseModel):
    error:str