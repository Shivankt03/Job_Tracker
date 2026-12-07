from pydantic import BaseModel, Field,ConfigDict
from typing import Literal

class ApplicationCreate(BaseModel):
    company: str = Field(min_length=2)
    role: str
    status: Literal["Applied","interview","Selected","Regected"]
    salary: int = Field(gt=0)
 
class ApplicationUpdate(BaseModel):
    company: str = Field(min_length=2)
    role: str
    status: Literal["Applied","interview","Selected","Regected"]
    salary: int = Field(gt=0)
         
         
class ApplicationResponse(BaseModel):
    id: int
    company: str
    role: str
    status: str
    salary: int
    
    model_config= ConfigDict(from_attributes=True)
