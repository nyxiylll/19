from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import psycopg2
from psycopg2.extras import RealDictCursor

# SQLAlchemy Setup
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:aman@localhost/fastapi"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Raw Psycopg2 Connection Setup
try:
    conn = psycopg2.connect(
        host="localhost",
        database="fastapi",
        user="postgres",
        password="aman",
        cursor_factory=RealDictCursor,
    )
    cursor = conn.cursor()
    print("Database connection was successful")
except Exception as e:
    print(f"Failed to connect to database: {e}")
    conn = None
    cursor = None


# Dependency for SQLAlchemy
def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()
