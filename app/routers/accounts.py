from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db, Base, engine
from .. import models, schemas

router = APIRouter(prefix="/accounts", tags=["accounts"])

# Create tables at startup (simple dev convenience)
Base.metadata.create_all(bind=engine)

@router.post("/", response_model=schemas.AccountOut, status_code=201)
def create_account(payload: schemas.AccountCreate, db: Session = Depends(get_db)):
    account = models.Account(currency=payload.currency, name=payload.name, owner_id=1)  # TODO: derive from auth
    db.add(account)
    db.commit()
    db.refresh(account)
    return account
