import os
from pathlib import Path

import pandas as pd
import pm4py
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

XES_PATH = Path("data") / "BPI_Challenge_2019.xes"
TABLE_NAME = "p2p_events"

load_dotenv()

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise ValueError("DATABASE_URL was not found in the .env file.")

if not XES_PATH.exists():
    raise FileNotFoundError(f"XES file not found: {XES_PATH.resolve()}")

print("Step 1: Reading the XES file...")
print("This may take several minutes.")

events = pm4py.read_xes(str(XES_PATH))

print(f"Loaded {len(events):,} event rows.")

print("Step 2: Selecting and cleaning columns...")

clean_events = events[
    [
        "case:Purchasing Document",
        "case:Item",
        "case:Vendor",
        "concept:name",
        "time:timestamp",
    ]
].copy()

clean_events["case_id"] = (
    clean_events["case:Purchasing Document"].astype(str)
    + "-"
    + clean_events["case:Item"].astype(str)
)

clean_events = clean_events.rename(
    columns={
        "case:Purchasing Document": "purchasing_document",
        "case:Item": "item",
        "case:Vendor": "vendor",
        "concept:name": "activity",
        "time:timestamp": "event_timestamp",
    }
)

clean_events["event_timestamp"] = pd.to_datetime(
    clean_events["event_timestamp"],
    utc=True,
    errors="coerce",
)

clean_events = clean_events[
    [
        "case_id",
        "purchasing_document",
        "item",
        "vendor",
        "activity",
        "event_timestamp",
    ]
]

clean_events = clean_events.dropna(
    subset=["case_id", "activity", "event_timestamp"]
)

print(f"Rows ready for PostgreSQL: {len(clean_events):,}")
print(f"Unique cases: {clean_events['case_id'].nunique():,}")

print("Step 3: Connecting to PostgreSQL...")

engine = create_engine(database_url)

with engine.connect() as connection:
    connection.execute(text("SELECT 1;"))

print("PostgreSQL connection successful.")

print("Step 4: Loading events into PostgreSQL...")
print("This can take several minutes. Do not close the terminal.")

clean_events.to_sql(
    TABLE_NAME,
    engine,
    if_exists="replace",
    index=False,
    chunksize=5000,
    method="multi",
)

print("Step 5: Creating indexes...")

with engine.begin() as connection:
    connection.execute(
        text(
            """
            CREATE INDEX IF NOT EXISTS idx_p2p_events_case_id
            ON p2p_events (case_id);
            """
        )
    )

    connection.execute(
        text(
            """
            CREATE INDEX IF NOT EXISTS idx_p2p_events_vendor
            ON p2p_events (vendor);
            """
        )
    )

    connection.execute(
        text(
            """
            CREATE INDEX IF NOT EXISTS idx_p2p_events_activity
            ON p2p_events (activity);
            """
        )
    )

    connection.execute(
        text(
            """
            CREATE INDEX IF NOT EXISTS idx_p2p_events_timestamp
            ON p2p_events (event_timestamp);
            """
        )
    )

with engine.connect() as connection:
    database_rows = connection.execute(
        text("SELECT COUNT(*) FROM p2p_events;")
    ).scalar()

print("\nLoading complete.")
print(f"PostgreSQL table: {TABLE_NAME}")
print(f"Rows stored: {database_rows:,}")