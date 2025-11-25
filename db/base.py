from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from configs.aws_db_config import (
    DB_HOST, DB_PASSWORD, DB_SCHEMA, DB_USERNAME, MYSQL_DB_PORT
)

SQLALCHEMY_DATABASE_URL = (
    f"mysql+pymysql://{DB_USERNAME}:{DB_PASSWORD}@{DB_HOST}:{MYSQL_DB_PORT}/{DB_SCHEMA}"
)

engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
