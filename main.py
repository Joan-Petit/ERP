from fastapi import FastAPI
import uvicorn
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from core.limiter import limiter
from routers import users, auth, me, products, stock

app = FastAPI()
app.state.limiter = limiter

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(me.router)
app.include_router(products.router)
app.include_router(stock.router)

if __name__ == '__main__':
    uvicorn.run(
        "main:app",
        host='localhost',
        port=8080,
        reload=True
    )