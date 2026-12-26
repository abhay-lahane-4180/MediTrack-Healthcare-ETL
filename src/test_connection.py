
from sqlalchemy import text
from config.db_config import engine

try:
    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT DATABASE();")
        )

        database_name = result.scalar()

        print("MYSQL CONNECTION SUCCESSFUL!")
        print("Connected Database:", database_name)

except Exception as error:
    print("MYSQL CONNECTION FAILED!")
    print(error)
