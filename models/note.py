from pydantic import BaseModel



class Note(BaseModel):
    ttile: str
    desc: str
    important: bool = False