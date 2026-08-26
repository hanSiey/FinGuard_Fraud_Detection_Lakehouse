from pyspark import pipelines as dp
from pyspark.sql.dataframe import DataFrame
from pyspark.sql import functions as F

@dp.table(
    name="finguard.gold.transaction_count_by_minute",
    comment="Used to detect suspicious activity",
)
def transaction_count_by_minute() -> DataFrame:

    transactions = spark.readStream.table("finguard.silver.transactions")
    transactions_with_watermark = transactions.withWatermark("transaction_timestamp", "5 minutes")

    transaction_count_df = transactions_with_watermark.groupBy(
        F.window("transaction_timestamp", "5 minutes"),
        "customer_id",
    ).agg(
        F.count("*").alias("transaction_count")
    ).select(
        F.col("window.start").alias("transaction_timestamp"),
        F.col("window.end").alias("window_end"),
        F.col("transaction_count")
    )

    return transaction_count_df
