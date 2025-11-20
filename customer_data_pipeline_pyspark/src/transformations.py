from pyspark.sql.functions import col, when

def clean_data(df):
    return df.dropna()              .withColumn("transactions", col("transactions").cast("integer"))

def add_loyalty_score(df):
    return df.withColumn(
        "loyalty_score",
        when(col("loyalty_tier") == "Platinum", 100)
        .when(col("loyalty_tier") == "Gold", 70)
        .when(col("loyalty_tier") == "Silver", 40)
        .otherwise(10)
    )
