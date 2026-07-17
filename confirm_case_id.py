from pathlib import Path

import pm4py

xes_path = Path("data") / "BPI_Challenge_2019.xes"

print("Reading the XES file...")
events = pm4py.read_xes(str(xes_path))

events["case_id"] = (
    events["case:Purchasing Document"].astype(str)
    + "-"
    + events["case:Item"].astype(str)
)

print("\nCase-ID check")
print(f"Total event rows: {len(events):,}")
print(f"Unique purchasing documents: {events['case:Purchasing Document'].nunique():,}")
print(f"Unique document-item cases: {events['case_id'].nunique():,}")

print("\nSample generated case IDs:")
print(
    events[
        [
            "case_id",
            "case:Purchasing Document",
            "case:Item",
            "case:Vendor",
            "concept:name",
            "time:timestamp",
        ]
    ]
    .head(15)
    .to_string(index=False)
)