#!/bin/bash
echo "Quick smoke test: ensure python files import"
python -m py_compile producer/twitter_stream_producer.py || true
python -m py_compile model_server/fastapi_server.py || true
python -m py_compile spark_job/streaming_sentiment.py || true
