In 2019 Lakes Superior, Erie and Ontario reached their highest monthly water levels since gauges on them began in 1860. At Cleveland, Lake Erie stood 175.14 metres above the datum in June 2019, almost 2 metres higher than its low of February 1936. This dataset gives the monthly mean water level of Lakes Superior, Michigan-Huron, Erie and Ontario since 1860, from one long-running NOAA gauge on each lake.

## What stands out

- **The lows came in the 1920s and 1930s**: Superior was lowest at Duluth in April 1926, Ontario at Oswego in November 1934 and Erie at Cleveland in February 1936.
- **Lake Michigan-Huron is the exception**: at Harbor Beach its highest monthly level was in June 1886 and its lowest in March 1964, and it peaked in 2020 below its 1886 level. The official lake-wide records, which begin in 1918, put the record low in January 2013 and the record high in October 1986; at Harbor Beach, January 2013 was only about 1 cm above March 1964.
- **Levels swing by metres over decades**: each lake has moved about 1.4 to 2.1 metres between its lowest and highest month since 1860.

## Data

- `data/great-lakes-water-levels.csv`: one row per lake and month from 1860: the monthly mean water level at the lake's gauge, in metres above the International Great Lakes Datum (IGLD 1985), as published by NOAA.

Gauges: Duluth, Minnesota (Superior), Harbor Beach, Michigan (Michigan-Huron, which is one body of water at one level), Cleveland, Ohio (Erie) and Oswego, New York (Ontario). A single gauge can differ from the lake-wide average that agencies use for official records, especially in short spells of wind and storms, so records here are records at these gauges. The Duluth series is missing 119 months, all but one of them between 1860 and 1887.

## Source and licence

NOAA Center for Operational Oceanographic Products and Services (CO-OPS), [Tides and Currents](https://tidesandcurrents.noaa.gov/) data API, monthly mean water levels at stations 9099064, 9075014, 9063063 and 9052030, datum IGLD 1985. NOAA data are works of the US federal government and in the public domain; see CO-OPS's [disclaimers](https://tidesandcurrents.noaa.gov/disclaimers.html).

## Upkeep

Updated monthly. NOAA adds each month's mean shortly after the month ends; a GitHub Actions job runs on the 6th of each month, rebuilds the file from the CO-OPS API with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file, no lost months) and commits to the main branch if it passes. The figures quoted above are to November 2026.
