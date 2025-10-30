# Lightweight Streamlit dashboard that reads JSON files written by the Spark job
import streamlit as st
import pandas as pd
import glob, json, os

st.title("Real-Time Sentiment Dashboard (Starter)")

files = glob.glob("spark_job/output/*.json")
rows = []
for f in files:
    try:
        with open(f, "r") as fh:
            for line in fh:
                try:
                    rows.append(json.loads(line))
                except:
                    pass
    except:
        pass

if not rows:
    st.write("No data available yet. Run the producer and spark job to generate data.")
else:
    df = pd.DataFrame(rows)
    st.write("Total records:", len(df))
    st.dataframe(df.head(50))
    if 'sentiment' in df.columns:
        st.bar_chart(df['sentiment'].value_counts())
