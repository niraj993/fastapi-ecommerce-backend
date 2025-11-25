from sqlalchemy import create_engine
from services.secret_manager_service import get_db_secret
from configs.aws_db_creds import DB_USERNAME,DB_HOST,DB_PASSWORD,DB_SCHEMA_NAME,MYSQL_DB_PORT
from typing import Dict


def build_database_url(credentials:Dict[str, str | int] = get_db_secret())->str:
    return (f"mysql+mysqlconnector://{credentials[DB_USERNAME]}:{credentials[DB_PASSWORD]}"f"@{credentials[DB_HOST]}:{MYSQL_DB_PORT}/{credentials[DB_SCHEMA_NAME]}")

DATABASE_URL = build_database_url() 
engine = create_engine(DATABASE_URL)