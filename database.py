from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
# from model import Product



# db_url = "mssql+pyodbc://@SANTANU\\SQLEXPRESS01/FastAPI_DB?driver=ODBC+Driver+18+for+SQL+Server&trusted_connection=yes"
# db_url = "mssql+pyodbc://@localhost,1433/FastAPI_DB?driver=ODBC+Driver+18+for+SQL+Server&trusted_connection=yes"
db_url = (
    "mssql+pyodbc://@SANTANU\\SQLEXPRESS01/FastAPI_DB"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&trusted_connection=yes"
    "&Encrypt=no"
)



engine = create_engine(db_url,echo=True)
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)