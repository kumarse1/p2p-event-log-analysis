from pathlib import Path

import pm4py

xes_path = Path("data") / "BPI_Challenge_2019.xes"

if not xes_path.exists():
    raise FileNotFoundError(
        f"Could not find the XES file at: {xes_path.resolve()}"
    )

print("Found the XES file:")
print(xes_path.resolve())

print("\nReading the XES file...")
print("This is a large file, so it may take several minutes.")

events = pm4py.read_xes(str(xes_path))

print("\nXES file loaded successfully.")
print(f"Number of events: {len(events):,}")
print(f"Number of columns: {len(events.columns)}")

print("\nAvailable columns:")

for column in events.columns:
    print(f" - {column}")

print("\nFirst five rows:")
print(events.head().to_string())