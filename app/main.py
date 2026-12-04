from copy import error
from fastapi import FastAPI, Response, status, HTTPException, Depends
from typing import Optional, List
import psycopg
import time
from psycopg.rows import dict_row
from sqlalchemy.orm import Session
from . import models, schemas
from .database import engine, get_db
from .routers import post, user, auth

# from passlib.context import CryptContext
# pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto') removed this code

models.Base.metadata.create_all(bind=engine) #automatically creates your database tables in PostgreSQL when the server starts.

app = FastAPI() #creates the main FastAPI application instance.


while True:
    try:
        conn = psycopg.connect("host=localhost dbname=social-media user=postgres password=Password@007",
                         connect_timeout=5, row_factory=dict_row)
        cursor = conn.cursor()
        print("Database connection was successful") 
        break   

    except Exception as error:
        print("Connecting to database failed")
        print("Error: ", error)
        time.sleep(2) 

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Hello World"}

