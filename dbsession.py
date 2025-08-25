
from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from core.settings import variables

Url_for_sqlalchemy = variables.DATABASE_URL
engine = create_engine(Url_for_sqlalchemy)
print(Url_for_sqlalchemy)



SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

class dbsession():
    @staticmethod
    def get_db() -> Generator:
        print(" Generating a database session ")
        try:
            db = SessionLocal()
            yield db
        finally:
            db.close()

