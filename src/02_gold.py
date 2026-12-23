# Databricks notebook source
dbutils.widgets.text("catalog", "dev")
dbutils.widgets.text("schema", "dab_dev")
target = f"{dbutils.widgets.get('catalog')}.{dbutils.widgets.get('schema')}"

spark.sql(f"""
  CREATE OR REPLACE TABLE {target}.sales_by_city AS
  SELECT city, SUM(amount) AS total FROM {target}.orders GROUP BY city
""")
