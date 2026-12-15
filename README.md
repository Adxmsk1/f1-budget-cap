# F1 budget cap

In 2021 Formula 1 capped team spending at $145m (falling to $135m by 2023) to stop the richest teams from buying
championships, after Mercedes had won seven constructors' titles in a row. This project pulls 13 seasons (2014-2026) of
results, qualifying, pit stops and standings from a public API, models them in SQL and builds a Power BI report to see
whether the cap worked.

It partly did. Title fights have been closer on average and more teams win races, but the gap between the front and
the back of the grid has hardly changed.

![Who can win](output/powerbi_exports/03_who_can_win.png)

The project uses Python (requests, pandas, matplotlib), SQL in DuckDB, pytest and Power BI (DAX measures, with the model
and pages saved as TMDL and PBIR), plus PowerShell scripts that build and save the Power BI report.

## Data

All of the data comes from the [Jolpica F1 API](https://github.com/jolpica/jolpica-f1) (`api.jolpi.ca`), which replaced
the old Ergast API and doesn't need a key. That gives 5,479 race results, 5,458 qualifying entries, 9,870 pit stops and
the final standings for every season.

Notes on each column, and on the data problems I had to deal with, are in
[`data/processed/data_dictionary.md`](data/processed/data_dictionary.md).

## How it's put together

```
Jolpica API -> scripts/ingest.py -> data/raw/*.csv
            -> scripts/build_db.py -> f1.duckdb (raw tables + views from sql/01_schema.sql)
            -> scripts/check_data.py (sql/03_checks.sql)
            -> scripts/export_processed.py -> data/processed/*.csv (star schema)
            -> Power BI
```

- `scripts/ingest.py` pages through each endpoint season by season and writes one raw CSV per entity.
- `sql/01_schema.sql` parses lap and pit stop times, flags each season as before or after the cap and works out each
  team's share of the points for the concentration measure (HHI).
- `sql/03_checks.sql` holds the data checks described below.
- `scripts/export_processed.py` writes the star schema that Power BI loads, which has four dimension tables and five
  fact tables, each with a stated grain (listed in [`powerbi/README.md`](powerbi/README.md)).
- `sql/02_analysis.sql` holds the queries behind the findings, which `scripts/run_analysis.py` runs.
- `powerbi/` is a Power BI project (PBIP) saved as text, so the model and report pages can be read and compared in git.

## Data quality and testing

`sql/03_checks.sql` holds ten checks that run after every build. Each one is a query that returns any rows breaking a
rule, so an empty result means the check has passed. Between them they check for:

- one row per driver per race, and no missing keys
- every season from 2014 to 2026 loaded, and every race with a full grid (catches a page lost during ingest)
- points never negative, grid and finishing positions in a sensible range
- exactly one constructors' leader per season
- qualifying times within a believable range
- every pit stop matching a race result, and only a handful of pit stops without a time

If any check fails, `run_pipeline.py` stops before the export, so Power BI never picks up a bad load. The checks were
useful from the first run, which found nine pit stops with no time when my notes said there were two.

`tests/` has unit tests (pytest) for the parsing in `ingest.py` and for the SQL views, which use a few hand-made rows
in an in-memory DuckDB. They include a race whose results are split across two API pages, and a test that the
duplicate check really does catch a duplicate.

## Decisions I made

- I used DuckDB because it runs locally from a single file with no server to set up and reads CSVs directly, so the
  whole build can be reproduced on any laptop.
- The raw data is kept exactly as it arrives, and all the cleaning happens in SQL views on top of the raw tables. That
  way I can change a rule and rebuild without calling the API again.
- The data starts in 2014, when the current hybrid engine rules came in, which gives seven seasons before the cap and
  six after without mixing in a different era of cars.
- `fact_results` only holds classified finishers. Retirements have no finishing position, so they would distort
  "places gained", but they are still in the raw table.
- Pit stops of 60 seconds or more are left out of the pit crew comparison, because a stop that long is a penalty or a
  repair. They are still in the data.
- Every export query has an `order by`, so re-running the pipeline gives identical files and a clean git diff.

## Problems I hit

- The API returns at most 100 rows a page, and a single race's results can be split across two pages. If races were
  keyed only by round, the second page would overwrite the first, so the ingest merges them (and there's a test for
  this).
- The API returns 429 errors if requests come in too fast, so the ingest backs off using the `Retry-After` header.
- Pit stops can only be requested one race at a time instead of for a whole season, and some races have none at all.
- Most pit stop times are plain seconds, but a few come through as `M:SS.sss` and nine are blank.
- Stand-in drivers (André Lotterer at Spa 2014 and Jenson Button at Monaco 2017) have no championship position.

## What I found

There's more detail in [`output/narrative_report.md`](output/narrative_report.md).

- The average title-winning margin fell from 227 to 199 points, although it varies more from year to year. Red Bull's
  451-point margin in 2023 is the most one-sided season in the data, before or after the cap.
- McLaren went from 9th (in 2015 and 2017) to back-to-back constructors' champions in 2024 and 2025.
- More teams win races, with 2.7 different winners a season before the cap and 3.3 since.
- The back of the grid is as far behind as it ever was.

## What I'd change or add next

- Incremental loads. The ingest pulls every season each time, but only the current season changes, so it should just
  fetch new rounds and append them.
- A proper warehouse and transformation layer. The SQL views would move easily into dbt models, with the checks as dbt
  tests, loading into something like Snowflake or Databricks.
- Scheduling, so the pipeline runs automatically after each race weekend.
- Sprint races. Sprint points come from a separate endpoint that isn't included yet, so race points don't add up
  exactly to the final standings in seasons with sprints.
- Portable Power BI sources. The report reads the CSVs from an absolute path, and a parameter for the project folder
  would let it open anywhere without re-running `generate_pbip.py`.

## Running it

You need Python 3.11 or newer.

```
pip install -r requirements.txt
python scripts/run_pipeline.py            # build the database from data/raw, check it, export data/processed
python scripts/run_pipeline.py --ingest   # same, but pull fresh data from the API first (takes a few minutes)
pytest                                    # unit tests
python scripts/run_analysis.py            # print the analysis queries
python scripts/export_chart_previews.py   # matplotlib previews in output/chart_previews
```

The Power BI report needs Power BI Desktop on Windows (see [`powerbi/README.md`](powerbi/README.md)). Screenshots of
every page are in [`output/powerbi_exports/`](output/powerbi_exports/).

## Other projects

- [LGPS sector review](https://github.com/Adxmsk1/lgps-benchmark): nine years of Local Government Pension Scheme data
  modelled in dbt, with a written report
- [Ibiza tourism economics](https://github.com/Adxmsk1/ibiza-tourism-economics): how much of Ibiza's hotel income growth
  comes from more guests and how much from higher prices, using Spain's INE statistics API, DuckDB and Power BI
- [The Journey of House](https://github.com/Adxmsk1/journey-of-house): seventeen years of house music releases from
  Discogs data
- [Tableau portfolio](https://github.com/Adxmsk1/tableau-portfolio): dashboards on chess, marathon running and ski
  jumping, built from data I downloaded and scraped myself
