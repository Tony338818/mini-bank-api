from pydantic import BaseModel


class Deposit(BaseModel):
    account_number: str
    account_name: str
    amount: float


class Withdraw(BaseModel):
    user_id: int
    amount: float
    pin: str


class Transfer(BaseModel):
    sender_acct: str
    recipient_acct: str
    amount: float
    pin: str
    description: str = ""


class Balance(BaseModel):
    account_number: str
    account_name: str
    pin: str