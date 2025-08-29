from pydantic import BaseModel

class ModStockRequest(BaseModel):
    product_id:int
    quantity:int