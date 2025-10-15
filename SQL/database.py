from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()
# URL de la base de datos
DATABASE_PASSWORD = os.getenv("DB_PASSWORD")
DATABASE_URL = f"mysql+pymysql://root:{DATABASE_PASSWORD}@localhost:3306/clase1"

# Creamos motor de la base de datos
engine = create_engine(DATABASE_URL, echo=True)

# clase base para definir los modelos 

Base = declarative_base()

# Configuracion de sesion
sessionLocal = sessionmaker(autoflusj=False, bind=engine)