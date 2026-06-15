# UK Road Traffic Pipeline

Small script using [dlt](https://dlthub.com/) that loads [road traffic statistics](https://roadtraffic.dft.gov.uk/) 
from the United Kingdom's [Department for Transport](https://dft.gov.uk) using its public
[REST API](https://roadtraffic.dft.gov.uk/api-documentation).

## Usage

1. Install the requirements, `dlt` and ancillary packages, with `pip`:

```shell
pip install -r requirements
```

2. Run the ingestion pipeline for a Great Britain road of your choice:

```shell
python road_traffic_pipeline.py --road_name A4130
```

> [!NOTE]
> The `--road_name` parameter is optional. If you don't use it, the pipeline will process **all**
> the roads of the UK.

3. Explore the data in your browser running the `dlt` command:

```shell
dlt pipeline road_traffic_dft show
```

Additionally, you can also use [DuckDB](https://duckdb.org/install/) to manually run SQL queries
on the ingested data.
