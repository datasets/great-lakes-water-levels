"""Build monthly mean water levels of the Great Lakes since 1860, from one long-running NOAA CO-OPS gauge on each lake:
  Lake Superior        Duluth, MN        9099064
  Lake Michigan-Huron  Harbor Beach, MI  9075014  (Michigan and Huron are one body of water, at one level)
  Lake Erie            Cleveland, OH     9063063
  Lake Ontario         Oswego, NY        9052030
Reads the CO-OPS data API (product monthly_mean, datum IGLD 1985, metric) and keeps the monthly mean water level (the
MSL column). Writes data/great-lakes-water-levels.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import datetime
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = ("https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?product=monthly_mean&station={st}&datum=IGLD&units=metric"
       "&time_zone=gmt&format=csv&begin_date=18600101&end_date={end}")
GAUGES = [("Superior", "9099064", "Duluth, MN"), ("Michigan-Huron", "9075014", "Harbor Beach, MI"),
          ("Erie", "9063063", "Cleveland, OH"), ("Ontario", "9052030", "Oswego, NY")]


def main():
    end = datetime.date.today().strftime("%Y%m%d")
    out = []
    for lake, st, name in GAUGES:
        req = urllib.request.Request(URL.format(st=st, end=end), headers={"User-Agent": UA})
        reader = csv.reader(io.StringIO(urllib.request.urlopen(req, timeout=120).read().decode("utf-8")))
        head = [h.strip() for h in next(reader)]
        assert head[:2] == ["Year", "Month"] and "MSL" in head and "Inferred" in head, head
        i_msl, i_inf = head.index("MSL"), head.index("Inferred")
        n = 0
        for r in reader:
            if not r or not r[i_msl].strip():
                continue
            assert r[i_inf].strip() in ("", "0"), (st, r)  # NOAA marks no value as inferred; stop if that changes
            out.append([f"{int(r[0])}-{int(r[1]):02d}", lake, st, name, r[i_msl].strip()])
            n += 1
        assert n > 1500, (st, n)
    out.sort(key=lambda o: ([g[0] for g in GAUGES].index(o[1]), o[0]))
    with open(ROOT / "data" / "great-lakes-water-levels.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "lake", "station_id", "station", "water_level"])
        w.writerows(out)
    print(f"{len(out)} rows, {min(o[0] for o in out)}..{max(o[0] for o in out)}")


if __name__ == "__main__":
    main()
