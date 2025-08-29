from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from schemas.stock import ModStockRequest
from models import User, Product
from dependencies import get_db_connection
from security.permissions import require_roles, get_current_user
from slowapi import Limiter
from slowapi.util import get_remote_address

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.post("/mod-stock")
@limiter.limit("50/minute")
def mod_stock(
    request: Request,
    mod_stock_product: ModStockRequest,
    db: Session = Depends(get_db_connection),
    current_user: User = Depends(require_roles([1,2,3]))
):
    
    product = db.query(Product).filter(Product.id == mod_stock_product.product_id).first()
    if not product:
        raise HTTPException(status_code=400, detail="No existe un producto con esta ID")
    
    new_stock = product.stock + mod_stock_product.quantity

    if new_stock < 0:
        raise HTTPException(status_code=400, detail="El stock no puede ser negativo")

    try:
        product.stock = new_stock
        db.commit()
        db.refresh(product)

        return {
            "detail": "Stock modificado correctamente",
            "product_id": product.id,
            "new_stock": product.stock
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))