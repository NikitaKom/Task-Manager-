
from sqlalchemy import text

from app.db.db import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))
        print("Connection Succesful!")
        print(result.scalar())

except Exception as error:
    print("Conection Failed:")
    print(error)

finally:
    engine.dispose()
