import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

load_dotenv()

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise ValueError(
        "DATABASE_URL was not found. Check that the .env file is in the project folder."
    )

try:
    engine = create_engine(database_url)

    with engine.connect() as connection:
        version = connection.execute(
            text("SELECT version();")
        ).scalar()

    print("PostgreSQL connection successful.")
    print(version)

except SQLAlchemyError as exc:
    print("PostgreSQL connection failed.")
    print(exc)