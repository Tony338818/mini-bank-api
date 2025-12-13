import datetime
from jose import jwt
from jose.exceptions import ExpiredSignatureError, JWTError

def createToken(user_id, firstname):
    payload = {
        'userId': user_id,
        'firstname': firstname,
        'exp': int((datetime.datetime.utcnow() + datetime.timedelta(hours=1)).timestamp())
    }
    token = jwt.encode( payload,'notMuch0fASecretNowAreY0u',algorithm='HS256' )
    return token



