# Power BI report for the F1 budget cap project

`F1 Budget Cap.pbip` is a Power BI project in the text-based PBIP format, so the model (TMDL) and report pages (PBIR
JSON) can be read and compared in git. It opens in Power BI Desktop with the data already loaded.

The report has a cover, six sections (title fights, who can win, pace, pit stops, points and individual teams) and a
summary page at the end. Most pages have season and era slicers, and the commentary on each page is written by DAX
measures, so it changes with the selection.

## Data source

Each table loads `data\processed\<table>.csv` from the project folder. If you move the folder, change the source in
Power BI under Transform data > Data source settings, then refresh.

Page images are in `output/powerbi_exports/`.

## Model

| Table | Grain |
|---|---|
| `dim_season` | season, with `is_post_cap` and the cap amount |
| `dim_driver`, `dim_constructor`, `dim_race` | the usual lookups |
| `fact_results` | driver x race |
| `fact_qualifying` | driver x qualifying session |
| `fact_pitstops` | one row per stop |
| `fact_constructor_standings`, `fact_driver_standings` | final standings each season |
