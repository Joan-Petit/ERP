from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from schemas.products import AddProductRequest, DelProductRequest, ProductSchema
from models import User, Product
from dependencies import get_db_connection
from security.permissions import require_roles, get_current_user
from slowapi import Limiter
from slowapi.util import get_remote_address

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.get("/products")
@limiter.limit("50/minute")
def get_all_products(
    request: Request,
    db: Session = Depends(get_db_connection),
    current_user: User = Depends(get_current_user)
) -> list[ProductSchema]:
    
    products = db.query(Product).all()

    return products

@router.get("/products/{id}")
@limiter.limit("20/minute")
def get_product(
    request: Request,
    id: int,
    db: Session = Depends(get_db_connection),
    current_user: User = Depends(get_current_user)
) -> ProductSchema:
    
    product = db.query(Product).filter(Product.id == id).first()

    if not product:
        raise HTTPException(status_code=400, detail="No existe un producto con esta ID")

    else:
        return product

@router.post("/products/create")
@limiter.limit("5/minute")
def create_product(
    request: Request, 
    new_product: AddProductRequest, 
    db: Session = Depends(get_db_connection),
    current_user: User = Depends(require_roles([1,3]))
):
    
    existing_product = db.query(Product).filter(Product.name == new_product.name).first()
    if existing_product:
        raise HTTPException(status_code=400, detail="Ya existe un producto con este nombre")
    
    new_product = Product(
        name = new_product.name,
        description = new_product.description,
        price = new_product.price,
        stock = 0
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return {'detail': 'Producto creado correctamente', 'product_id': new_product.id, 'product_name': new_product.name}


@router.delete("/products/delete")
@limiter.limit("5/minute")
def delete_product(
    request: Request,
    del_product: DelProductRequest,
    db: Session = Depends(get_db_connection),
    current_user: User = Depends(require_roles([1,3]))
):
    existing_product = db.query(Product).filter(Product.id == del_product.id).first()
    if not existing_product:
        raise HTTPException(status_code=400, detail="No existe un producto con esta ID")
    
    db.delete(existing_product)
    db.commit()

    return {"detail": f"Producto {del_product.id} eliminado correctamente"}