from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/pickleball_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker (
    autoflush= False,
    autocommit= False,
    bind= engine 
)

class Base (DeclarativeBase):
    pass

def get_db():
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()

