from fastapi import status, HTTPException, APIRouter
from app.database import conn, cursor
from app.schema import UserOut, UserCreate
from app.utils import hash_password

router = APIRouter(
    prefix="/user",
    tags=["user"]
)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def create_user(user: UserCreate):
    hashed = hash_password(user.password)
    try:
        cursor.execute(
            """INSERT INTO users (email, password) VALUES (%s, %s) RETURNING *""",
            (user.email, hashed),
        )
        new_user = cursor.fetchone()
        conn.commit()
        return new_user
    except Exception as e:
        if conn:
            conn.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Could not create user"
        )


@router.get("/{id}", response_model=UserOut)
def get_user(id: int):
    cursor.execute("""SELECT * FROM users WHERE id = %s""", (str(id),))
    user = cursor.fetchone()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return user
