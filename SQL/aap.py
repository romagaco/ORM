from SQL.database import engine, Base
from SQL.models import User
from sqlalchemy.orm import sessionmaker

# Creamos las tablas en la base de datos 

if __name__ -- "__main__":
    print("Insertando usuario en la bas e de datos...")
    Base.metadata.create_all(blind=engine)
    print("Base de datos lista!")
    try:
        print("Insertando datos..")
        # Configuramos el inicio de sesion
        SessionLocal = sessionmaker(autoflush=False, bind=engine)
        db = SessionLocal()

        new_user = User(name="raquel", age=20)

        #Agregar el usuario como una fila
        db.add(new_user)
        db.commit()
        print("Usuario insertado con exito")
    except Exception as e:
        db.rollback()
        print("El usuario no pudo ser ingresado...")
