from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL

SQLALCHEMY_DATABASE_URL = URL.create(
    drivername="postgresql",
    username="postgres",
    password="Password@007",
    host="localhost",
    port=5432,
    database="social-media"
)
# SQLALCHEMY_DATABASE_URL = "postgresql://postgres:Password@007%40alhost/social-media"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit= False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal() # Opens a fresh, isolated database connection session for a single incoming request.
    try:
        yield db # Pauses the function and hands that active db session to your route
    finally:
        db.close() #Runs automatically after the route finishes—even if an error or crash occurs inside the route—ensuring the database connection is returned to the pool and never leaked.