from fastapi import status, HTTPException, Response, Depends, APIRouter
from typing import List
from app.database import conn, cursor, get_db
from app.schema import PostCreate, PostResponse


router = APIRouter(
    prefix="/post",
    tags = ["post"]
)


@router.get("/", response_model=List[PostResponse])
def get_posts():
    cursor.execute("SELECT * FROM posts")
    posts = cursor.fetchall()
    return posts


@router.get("/{id}", response_model=PostResponse)
def by_id(id: int):
    cursor.execute("SELECT * FROM posts WHERE id = %s", (str(id),))
    post_id = cursor.fetchone()
    if not post_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Post not found"
        )
    return post_id


# ... (rest of your post routes)
