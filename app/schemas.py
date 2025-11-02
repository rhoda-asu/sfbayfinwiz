from __future__ import annotations
from pydantic import BaseModel, Field
from decimal import Decimal

class AccountCreate(BaseModel):
    currency: str = Field(default="USD", min_length=3, max_length=3)
    name: str | None = None

class AccountOut(BaseModel):
    id: int
    currency: str
    name: str | None

    class Config:
        from_attributes = True

class TransactionCreate(BaseModel):
    source_account_id: int
    dest_account_id: int
    amount: Decimal
    currency: str = Field(min_length=3, max_length=3)
    reference: str | None = None

class TransactionOut(BaseModel):
    id: int
    source_account_id: int
    dest_account_id: int
    amount: Decimal
    currency: str
    reference: str | None

    class Config:
        from_attributes = True
