# Databricks notebook source
dbutils.widgets.text("catalog", "dev")
dbutils.widgets.text("schema", "dab_dev")
target = f"{dbutils.widgets.get('catalog')}.{dbutils.widgets.get('schema')}"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {target}")
rows = [(1, "Pune", 500), (2, "Hyderabad", 900), (3, "Pune", 300), (4, "Solapur", 700)]
df = spark.createDataFrame(rows, "order_id INT, city STRING, amount INT")
df.write.mode("overwrite").saveAsTable(f"{target}.orders")