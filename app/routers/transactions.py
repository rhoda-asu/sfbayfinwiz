from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from decimal import Decimal
from ..db import get_db
from .. import models, schemas

router = APIRouter(prefix="/transactions", tags=["transactions"])

@router.post("/", response_model=schemas.TransactionOut, status_code=201)
def create_transaction(
    payload: schemas.TransactionCreate,
    db: Session = Depends(get_db),
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
):
    if not idempotency_key:
        raise HTTPException(status_code=400, detail="Missing Idempotency-Key header")

    # Validate currency consistency
    if payload.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")

    txn = models.Transaction(
        source_account_id=payload.source_account_id,
        dest_account_id=payload.dest_account_id,
        amount=payload.amount,
        currency=payload.currency,
        reference=payload.reference,
        idempotency_key=idempotency_key,
    )
    db.add(txn)

    # Basic double-entry style: two ledger lines
    db.add(models.LedgerEntry(txn_id=txn.id, account_id=payload.source_account_id, delta=Decimal("-1") * payload.amount))
    db.add(models.LedgerEntry(txn_id=txn.id, account_id=payload.dest_account_id, delta=payload.amount))

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        # Return the existing transaction if same idempotency key
        existing = db.query(models.Transaction).filter(models.Transaction.idempotency_key == idempotency_key).first()
        if existing:
            return existing
        raise HTTPException(status_code=409, detail="Transaction conflict")
    db.refresh(txn)
    return txn
