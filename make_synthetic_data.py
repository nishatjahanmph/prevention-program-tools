"""Create the synthetic example files used by all five tools.

Every record is invented by a random number generator with a fixed seed.
No real person, clinic or program is represented.

    python make_synthetic_data.py
"""
import csv
import datetime as dt
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
rng = random.Random(20261204)


def visits(n=2400):
    rows = []
    day = dt.date(2025, 1, 6)
    for i in range(n):
        if i % 8 == 0:
            day += dt.timedelta(days=1)
        language = rng.choices(["English", "Spanish", "Navajo", "Other"], [62, 26, 9, 3])[0]
        county = rng.choices(["urban", "rural", "frontier"], [50, 35, 15])[0]
        miles = max(1, round(rng.gauss({"urban": 6, "rural": 28, "frontier": 61}[county], 8)))
        ride = "no" if rng.random() < (0.12 + miles / 200) else "yes"
        insured = "no" if rng.random() < 0.18 else "yes"
        prior = rng.choices([0, 1, 2, 3], [60, 25, 10, 5])[0]
        age = rng.randint(16, 44)
        z = -2.1 + 0.018 * miles + (0.9 if ride == "no" else 0) + (0.6 if insured == "no" else 0) + 0.45 * prior
        if language == "Navajo":
            z += 0.8  # an unrecorded barrier (no interpreter) that a model without 'language' cannot see
        missed = 1 if rng.random() < 1 / (1 + math.exp(-z)) else 0
        if rng.random() < 0.06:
            ride = ""  # not recorded
        rows.append({"client_id": f"C{i + 1:05d}", "visit_date": day.isoformat(), "age": age, "language": language,
                     "county_type": county, "miles_to_clinic": miles, "has_ride": ride, "insured": insured,
                     "prior_missed": prior, "missed_next": missed})
    return rows


def write(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("wrote", os.path.relpath(path, HERE), len(rows), "rows")


if __name__ == "__main__":
    data = visits()
    for tool in ("phdd", "dropoutwatch"):
        write(os.path.join(HERE, tool, "examples", "visits.csv"), data)
    # reach table: eligible people and people served, by group (invented counts)
    reach = [("English, urban", 4100, 2542), ("English, rural", 2300, 1357), ("Spanish, urban", 1800, 1044),
             ("Spanish, rural", 1250, 600), ("Navajo, frontier", 620, 229), ("Other languages", 240, 139),
             ("Unhoused", 9, 3)]
    write(os.path.join(HERE, "reachcheck", "examples", "groups.csv"),
          [{"group": g, "eligible": e, "served": s} for g, e, s in reach])
