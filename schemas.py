from pydantic import BaseModel
from typing import Optional, List

class BankStatement(BaseModel):
    bank_name: Optional[str] = None
    account_holder: Optional[str] = None
    account_number: Optional[str] = None
    statement_period: Optional[str] = None
    opening_balance: Optional[float] = None
    closing_balance: Optional[float] = None
    transactions: List[dict] = []  # {date, description, amount, balance}

class CashOrder(BaseModel):
    voucher_number: Optional[str] = None
    date: Optional[str] = None
    payer: Optional[str] = None
    payee: Optional[str] = None
    amount: Optional[float] = None
    amount_in_words: Optional[str] = None
    purpose: Optional[str] = None
    approver: Optional[str] = None

class Cheque(BaseModel):
    cheque_number: Optional[str] = None
    bank_name: Optional[str] = None
    date: Optional[str] = None
    payee: Optional[str] = None
    amount: Optional[float] = None
    amount_in_words: Optional[str] = None
    drawer: Optional[str] = None
    memo: Optional[str] = None

SCHEMA_MAP = {
    "bank_statement": BankStatement,
    "cash_order": CashOrder,
    "cheque": Cheque,
}