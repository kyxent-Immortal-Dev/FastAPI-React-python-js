from pydantic import BaseModel, Field

class GameSchema (BaseModel):
    id: int = Field(default=1)
    name : str = Field(default='gta IV')
    year : int = Field(default=2007)
    
    