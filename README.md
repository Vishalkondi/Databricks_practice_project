# dab-orders

A practice project that deploys a Databricks job as code, using Declarative Automation Bundles (formerly Databricks Asset Bundles).

## Pipeline

bronze -> gold -> quality_check

| Task | File | What it does |
|---|---|---|
| bronze | `src/01_bronze.py` | Saves sample orders |
| gold | `src/02_gold.py` | Totals sales by city |
| quality_check | `src/03_check.py` | Fails the job if any total is zero or negative |

## Run it

Change `host` in `databricks.yml` to your workspace URL. The workspace needs a catalog named `dev`.

```
databricks bundle validate
databricks bundle deploy
databricks bundle run orders_job
```

## Result

| city | total |
|---|---|
| Hyderabad | 900 |
| Pune | 800 |
| Solapur | 700 |

## Testing the quality check

I changed Solapur's amount to `-700`. The job failed at `quality_check` with this message:

`1 city total(s) are zero or negative in dev.dab_dev.sales_by_city`

After I changed it back to `700`, the totals were correct again.