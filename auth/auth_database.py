from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os


MYSQL_USER=os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD=os.getenv("MYSQL_PASSWORD", "rootpassword")
MYSQL_HOST=os.getenv("MYSQL_HOST", "db")
MYSQL_PORT=os.getenv("MYSQL_PORT", "3300")
MYSQL_DATABASE=os.getenv("MYSQL_DATABASE", "student_api")

DATABASE_URL=F"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}"

engine=create_engine(DATABASE_URL,
                      echo=True,
                      pool_pre_ping=True)

SessionLocal=sessionmaker(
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
