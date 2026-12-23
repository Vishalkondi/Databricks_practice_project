# Databricks notebook source
dbutils.widgets.text("catalog", "dev")
dbutils.widgets.text("schema", "dab_dev")
target = f"{dbutils.widgets.get('catalog')}.{dbutils.widgets.get('schema')}"

bad = spark.sql(f"SELECT * FROM {target}.sales_by_city WHERE total <= 0").count()
print(f"Bad rows: {bad}")

if bad > 0:
    raise Exception(f"{bad} city total(s) are zero or negative in {target}.sales_by_city")