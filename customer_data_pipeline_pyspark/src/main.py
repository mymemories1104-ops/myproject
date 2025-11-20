from pyspark.sql import SparkSession
from transformations import clean_data, add_loyalty_score
from utils import show_section

def main():
    spark = SparkSession.builder.appName("CustomerDataPipeline").getOrCreate()

    show_section("Loading raw data")
    df = spark.read.csv("../data/customers.csv", header=True, inferSchema=True)

    show_section("Cleaning data")
    df_clean = clean_data(df)

    show_section("Adding loyalty score")
    df_final = add_loyalty_score(df_clean)

    show_section("Final output")
    df_final.show(truncate=False)

    spark.stop()

if __name__ == "__main__":
    main()
