import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
from wordcloud import WordCloud

# Title of the app
st.title("CORD-19 Research Papers Analysis")
st.write("This Streamlit app explores a sample of the CORD-19 dataset.")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("metadata_sample.csv")
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    df["abstract_word_count"] = df["abstract"].fillna("").apply(lambda x: len(x.split()))
    return df

df = load_data()

# Show raw data
st.subheader("Sample Data")
st.write(df.head())

# Publications by Year
st.subheader("Publications by Year")
year_counts = df["year"].value_counts().sort_index()
st.bar_chart(year_counts)

# Top Journals
st.subheader("Top Journals by Number of Papers")
top_journals = df["journal"].value_counts().head(5)
st.bar_chart(top_journals)

# Word Cloud
st.subheader("Word Cloud of Paper Titles")
text = " ".join(df["title"].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
st.image(wordcloud.to_array())

# Interactive filter
st.subheader("Explore by Journal")
selected_journal = st.selectbox("Choose a journal", df["journal"].unique())
st.write(df[df["journal"] == selected_journal][["title", "publish_time", "authors"]])
