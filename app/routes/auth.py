from fastapi import APIRouter, HTTPException
from app.models.user_model import User, UserIn
from app.services.authServices import AuthServices

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
async def register_user(user: User):
    created =  AuthServices.register(user)

    if not created:
        raise HTTPException(
            status_code=400,
            detail="User could not be created"
        )

    return {"message": "User registered successfully"}


@router.post("/login")
@router.post("/login")
async def login_user(payload: UserIn):

    user, token, account = AuthServices.login(payload.email, payload.password)

    if user is None:
        raise HTTPException(status_code=401, detail=account or "Invalid credentials")

    return {
        "message": "Login successful",
        "token": token,
        "user": {
            "firstname": user.firstname,
            "lastname": user.lastname,
            "email": user.email,
        },
        "account": {
            "account_number": account.account_number
        }
    }
