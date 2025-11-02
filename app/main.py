from fastapi import FastAPI
from .config import get_settings
from .routers import health, accounts, transactions
from .db import Base, engine

settings = get_settings()

app = FastAPI(title=settings.app_name)

# (Dev convenience) create all tables on startup; for prod use Alembic migrations
Base.metadata.create_all(bind=engine)

app.include_router(health.router)
app.include_router(accounts.router)
app.include_router(transactions.router)

@app.get("/")
def root():
    return {"app": settings.app_name, "env": settings.app_env}
