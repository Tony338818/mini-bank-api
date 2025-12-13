from fastapi import APIRouter, HTTPException, Depends
from ..services.bankingServices import BankService, session, Accounts
from ..models.account_model import Deposit, Withdraw, Transfer, Balance
from ..dependency import get_current_user

router = APIRouter(prefix="/service", tags=["service"])


def get_user_account(user_id: int):
    acct = session.query(Accounts).filter_by(user_id=user_id).first()
    if not acct:
        raise HTTPException(status_code=404, detail="Account not found for this user")
    return acct


# Deposit
@router.post("/deposit")
def deposit(payload: Deposit, user=Depends(get_current_user)):
    result = BankService.Deposit(
        payload.account_number,
        payload.account_name,
        payload.amount
    )
    if "Invalid" in result or "failed" in result:
        raise HTTPException(status_code=400, detail=result)

    return {"status": "success", "message": result}


# Withdraw
@router.post("/withdraw")
def withdraw(payload: Withdraw, user=Depends(get_current_user)):
    user_id = user["userId"]

    # override user_id from token ONLY
    result = BankService.Withdraw(
        user_id,
        payload.amount,
        payload.pin
    )

    if "Insufficient" in result or "Invalid" in result or "failed" in result:
        raise HTTPException(status_code=400, detail=result)

    return {"status": "success", "message": result}


# Transfer
@router.post("/transfer")
def transfer(payload: Transfer, user=Depends(get_current_user)):
    user_id = user["userId"]
    
    user_account = get_user_account(user_id)
    
    # Verify sender_acct belongs to authenticated user
    if user_account.account_number != payload.sender_acct:
        raise HTTPException(
            status_code=403,
            detail="Cannot transfer from another user's account"
        )

    result = BankService.Transfer(
        payload.sender_acct,
        payload.recipient_acct,
        payload.amount,
        payload.pin,
        payload.description
    )

    if "Invalid" in result or "failed" in result:
        raise HTTPException(status_code=400, detail=result)

    return {"status": "success", "message": result}


# Check Balance
@router.get("/balance")
def balance(pin: str, user=Depends(get_current_user)):
    user_id = user["userId"]
    
    # Get authenticated user's account
    user_account = get_user_account(user_id)
    
    result = BankService.CheckBalance(
        user_account.account_number,
        f"{user_account.user.firstname} {user_account.user.lastname}",
        pin
    )

    if result in ["No account found", "Name doesn't match", "invalid Pin"]:
        raise HTTPException(status_code=400, detail=result)

    return {"balance": result}


# History
@router.get("/history")
def history(user=Depends(get_current_user)):
    user_id = user["userId"]
    
    # Get authenticated user's account
    user_account = get_user_account(user_id)
    
    result = BankService.History(user_account.id)
    return {"transactions": result}
