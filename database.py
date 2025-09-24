from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


# URL de la Base de datos 
DATABASE_URL =" mysql:///example.db"

#CREAMOS EL MOTOR DE LA BASE DE DATOS 
EMOTOR = create_engine(DATABASE_URL, echo=true)