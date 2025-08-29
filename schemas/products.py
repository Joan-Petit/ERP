from pydantic import BaseModel

class AddProductRequest(BaseModel):
    name:str
    description:str
    price:float
    stock:int = 0

class DelProductRequest(BaseModel):
    id:int

class ProductSchema(BaseModel):
    id:int
    name:str
    description:str
    price:float
    stock:int