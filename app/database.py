from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()
from sqlalchemy import URL, create_engine

connection_string = URL.create(
    'postgresql',
    username='koyeb-adm',
    password='npg_W14ZUqQwcCVP',
    host='ep-sweet-rice-a15xi663.ap-southeast-1.pg.koyeb.app',
    database='koyebdb',
)

engine = create_engine(connection_string)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
