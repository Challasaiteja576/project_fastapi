from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

MYSQL_USER="root"
MYSQL_PASSWORD="root"
MYSQL_HOST="localhost"
MYSQL_PORT="3300"
MYSQL_DATABASE="student_api"
DATABASE_URL=F"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}"

#connection
engine=create_engine(DATABASE_URL)

#session
Sessionlocal=sessionmaker(autocommit=False,
                          autoflush=False,
                          bind=engine
                          )

def get_db():
    db=Sessionlocal()
    try:
        yield db
    finally:
        db.close()

#BASE
Base=declarative_base()            