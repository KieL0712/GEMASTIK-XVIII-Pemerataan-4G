from pathlib import Path
import csv

folder = Path(__file__).resolve().parent
with (folder / 'results.csv').open(encoding='utf-8-sig') as f:
    data = list(csv.DictReader(f))

rows = []
# Compare ranks for the same 34 historical source boundaries.
columns = ['province','land_rank','settlement_rank','positions_gained','land_gap_km2','settlement_gap_km2']
def rank(field):
    # Competition ranking gives equal ranks to tied values.
    return {r['province']:1+sum(float(s[field])>float(r[field]) for s in data) for r in data}
land = rank('gap_km2')
homes = rank('settlement_gap_km2')
assert len(land)==len(homes)==len(data)==34
for r in data:
    p = r['province']
    rows.append([p,land[p],homes[p],land[p]-homes[p],r['gap_km2'],r['settlement_gap_km2']])
rows.sort(key=lambda r:r[2])

assert rows and all(len(r) == len(columns) for r in rows)
with (folder / 'detail.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(columns)
    writer.writerows(rows)
