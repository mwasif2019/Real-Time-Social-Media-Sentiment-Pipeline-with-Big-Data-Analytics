# Twitter stream producer stub.
# For quick testing this script can read from a sample file (sample_tweets.jsonl)
# or (if you add credentials) use tweepy to stream live tweets.
import os, json, time
from kafka import KafkaProducer

KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
TOPIC = os.getenv("KAFKA_TOPIC", "tweets")

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP,
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

def send_sample(filename="producer/sample_tweets.jsonl"):
    if not os.path.exists(filename):
        print("Sample tweets file not found:", filename)
        return
    with open(filename, "r") as f:
        for line in f:
            try:
                payload = json.loads(line.strip())
                producer.send(TOPIC, payload)
                print("Sent:", payload.get("text","")[:80])
                time.sleep(0.2)
            except Exception as e:
                print("Error:", e)

if __name__ == '__main__':
    send_sample()
