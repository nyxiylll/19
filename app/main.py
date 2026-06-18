from fastapi import FastAPI
from app.database import engine, Base
from .routers import posts, user , auth

# Initialize database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Include Routers
app.include_router(posts.router)
app.include_router(user.router)
app.include_router(auth.router)


@app.get("/")
def root():
    return {"message": "Welcome to my API"}
