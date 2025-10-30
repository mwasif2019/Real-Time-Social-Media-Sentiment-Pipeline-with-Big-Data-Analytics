# Simplified Spark Structured Streaming job that reads tweets from Kafka,
# does lightweight preprocessing, calls a local model server, and writes JSON output to disk.
import os, json
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col, udf
from pyspark.sql.types import StructType, StructField, StringType

KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
TOPIC = os.getenv("KAFKA_TOPIC", "tweets")
MODEL_SERVER = os.getenv("MODEL_SERVER_URL", "http://localhost:8000/predict")

spark = SparkSession.builder             .appName("tweet-sentiment-stream")             .getOrCreate()

schema = StructType([
    StructField("id", StringType()),
    StructField("text", StringType()),
    StructField("lang", StringType()),
    StructField("created_at", StringType()),
])

kafka_df = spark.readStream             .format("kafka")             .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP)             .option("subscribe", TOPIC)             .load()

json_df = kafka_df.selectExpr("CAST(value AS STRING) as json_str")             .select(from_json(col("json_str"), schema).alias("data"))             .select("data.*")

def clean_text(s):
    if not s:
        return ""
    import re
    s = s.replace("\n"," ")
    s = re.sub(r"http\S+|@\S+|#","", s)
    return s.strip()

clean_text_udf = udf(clean_text, StringType())
cleaned = json_df.withColumn("clean_text", clean_text_udf(col("text")))

# naive HTTP call to model server
import requests
def predict_sentiment(text):
    try:
        r = requests.post(MODEL_SERVER, json={"text": text}, timeout=5)
        return r.json().get("label", "NEUTRAL")
    except Exception as e:
        return "NEUTRAL"

predict_udf = udf(predict_sentiment, StringType())
predicted = cleaned.withColumn("sentiment", predict_udf(col("clean_text")))

# write results to JSON files for easy local testing
query = predicted.select("id","text","clean_text","sentiment","created_at")             .writeStream             .format("json")             .option("path", "spark_job/output")             .option("checkpointLocation", "spark_job/checkpoint")             .start()

query.awaitTermination()
