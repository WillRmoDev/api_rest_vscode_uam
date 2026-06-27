import os
from urllib.parse import quote_plus
 
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
 
load_dotenv()
 
DB_SERVER = os.getenv("DB_SERVER", "localhost")
DB_DATABASE = os.getenv("DB_DATABASE", "AdventureWorks2014")
DB_USERNAME = os.getenv("DB_USERNAME")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_DRIVER = os.getenv("DB_DRIVER", "ODBC Driver 18 for SQL Server")
DB_ENCRYPT = os.getenv("DB_ENCRYPT", "yes")
DB_TRUST_CERTIFICATE = os.getenv("DB_TRUST_CERTIFICATE", "yes")
 
connection_string = (
    f"DRIVER={{{DB_DRIVER}}};"
    f"SERVER={DB_SERVER};"
    f"DATABASE={DB_DATABASE};"
    f"UID={DB_USERNAME};"
    f"PWD={DB_PASSWORD};"
    f"Encrypt={DB_ENCRYPT};"
    f"TrustServerCertificate={DB_TRUST_CERTIFICATE};"
)
 
connection_url = f"mssql+pyodbc:///?odbc_connect={quote_plus(connection_string)}"
 
engine = create_engine(
    connection_url,
    pool_pre_ping=True,
    pool_recycle=1800,
)
 
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
 
 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
 
 
def test_connection():
    with engine.connect() as connection:
        return connection.execute(text("SELECT 1")).scalar()
