from jose import JWTError , jwt
from datetime import datetime , timezone , timedelta
from app.schema import TokenData
from fastapi import Depends , HTTPException , status
from fastapi.security import OAuth2PasswordBearer

SECRET_KEY = "hello "
ALGO = "HS256"
ACCESS_TOKEN_EXPIRE_MIN = 30

oauth_scheme = OAuth2PasswordBearer(tokenUrl="login")

def create_access_token(data:dict):
    payload = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MIN)
    payload.update({"exp" : expire})

    return jwt.encode(payload,SECRET_KEY,ALGO)

def verify_access_token(token : str , credentials_exception):
    try:
        payload = jwt.decode(token,SECRET_KEY,[ALGO])
        id : str  = payload.get("user_id")

        if id is None:
            raise credentials_exception
        token_data = TokenData(id= id)
    except JWTError:
        raise credentials_exception
    return token_data

def get_current_user(token : str = Depends(oauth_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    return verify_access_token(token, credentials_exception)
