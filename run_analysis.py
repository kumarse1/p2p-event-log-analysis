import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise ValueError("DATABASE_URL was not found in the .env file.")

sql_folder = Path("sql")
results_folder = Path("results")

results_folder.mkdir(exist_ok=True)

queries = {
    "average_cycle_time": sql_folder / "average_cycle_time.sql",
    "most_reworked_step": sql_folder / "most_reworked_step.sql",
    "sla_breaches": sql_folder / "sla_breaches.sql",
}

engine = create_engine(database_url)

for result_name, sql_file in queries.items():
    if not sql_file.exists():
        raise FileNotFoundError(f"SQL file not found: {sql_file}")

    print(f"Running {sql_file.name}...")

    sql_query = sql_file.read_text(encoding="utf-8")

    result_df = pd.read_sql_query(sql_query, engine)

    output_file = results_folder / f"{result_name}.csv"

    result_df.to_csv(output_file, index=False)

    print(f"Saved {len(result_df):,} rows to {output_file}")

print("\nAll analyses completed successfully.")