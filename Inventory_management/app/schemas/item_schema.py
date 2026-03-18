from pydantic import BaseModel

class ItemCreate(BaseModel):
    id: int
    name: str
    category: str


class ItemUpdate(BaseModel):
    name: str | None = None
    category: str | None = None