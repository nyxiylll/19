from fastapi import APIRouter, status, HTTPException, Depends
from app.database import conn, cursor
from app.utils import verify_password
from app.oauth2 import create_access_token
from fastapi.security.oauth2 import OAuth2PasswordRequestForm

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)


@router.post("/login")
def login(user_cred: OAuth2PasswordRequestForm = Depends()):
    cursor.execute(
        """SELECT id, email, password FROM users WHERE email = %s""",
        (user_cred.username,)
    )
    user = cursor.fetchone()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid credentials"
        )

    if not verify_password(user_cred.password, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid credentials"
        )

    access_token = create_access_token(data={"user_id": user["id"]})
    return {"access_token": access_token, "token_type": "bearer"}
