from pydantic import BaseModel, Field

class User(BaseModel):
    firstname: str
    lastname: str
    email: str = Field(..., pattern=r".+@gmail\.com$")
    password: str = Field(..., min_length=8)
    pin: str = Field(..., min_length=3, max_length=4)


class UserIn(BaseModel):
    email: str = Field(..., pattern=r".+@gmail\.com$")
    password: str = Field(..., min_length=8)

class UserOut(BaseModel):
    firstname: str
    email: str
    balance: float
    
