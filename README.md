
# Real-Time Sentiment Pipeline (Starter)
This is a starter scaffold for the Real-Time Social Media Sentiment Pipeline.
It contains example code for:
- Kafka producer (Twitter stream stub)
- Spark Structured Streaming job (reads from Kafka, calls model server)
- Model server (FastAPI) with a lightweight dummy predictor
- Model training stub (HuggingFace Trainer example)
- Airflow DAG stub
- Streamlit dashboard
- Docker Compose to run local infra (Kafka, ZK, Mongo, Postgres, MLflow)


**How to use**
1. Inspect files and update `.env` with your credentials (Twitter, Kafka).
2. Start infrastructure (docker-compose up -d) from the `infra/` folder.
3. Run `producer/twitter_stream_producer.py` (or use sample data).
4. Start model server: `docker build` the `model_server/` image or run `python model_server/fastapi_server.py`.
5. Run Spark job (requires PySpark configured): `spark-submit spark_job/streaming_sentiment.py`
6. Start Streamlit dashboard: `streamlit run dashboard/streamlit_app.py`

This scaffold is for development and learning. It uses lightweight stubs and placeholder logic so you can run quickly.
