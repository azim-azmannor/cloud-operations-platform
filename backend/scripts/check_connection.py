from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.database import engine


try:
    with engine.connect() as connection:
        print("Database connection successful!")

        result = connection.execute(
            text("SELECT current_database(), current_user")
        )

        database, user = result.one()

        print(f"Database: {database}")
        print(f"Connected as: {user}")

        result = connection.execute(
            text("SELECT * FROM persistence_test ORDER BY id")
        )

        print("\nService records:")

        for row in result.mappings():
            print(
                f"{row['id']}. "
                f"{row['service_name']} - "
                f"{row['status']}"
            )

except SQLAlchemyError as error:
    print("Database connection or query failed.")
    print(error)
    raise SystemExit(1)