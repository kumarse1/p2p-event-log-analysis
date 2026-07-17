from pathlib import Path

import pm4py

xes_path = Path("data") / "BPI_Challenge_2019.xes"

print("Reading the XES file...")
events = pm4py.read_xes(str(xes_path))

columns_to_check = [
    "case:Name",
    "case:Purchasing Document",
    "case:Item",
    "case:Vendor",
    "concept:name",
    "time:timestamp",
]

print("\nSample values:")
print(events[columns_to_check].head(20).to_string(index=False))

print("\nUnique-value counts:")
for column in columns_to_check:
    print(f"{column}: {events[column].nunique(dropna=True):,}")