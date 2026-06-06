import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("📊 Smart Analytics Tool")

uploaded_file = st.file_uploader("Upload CSV")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Preview")
    st.write(df.head())

    st.subheader("Missing Values")
    st.write(df.isnull().sum())

    st.subheader("Statistics")
    st.write(df.describe())

    # Histogram
    col = st.selectbox("Select column", df.select_dtypes(include=['int64','float64']).columns)
    plt.hist(df[col].dropna())
    st.pyplot()

    # Bar chart
    col2 = st.selectbox("Select column for bar chart", df.columns)
    df[col2].value_counts().head(10).plot(kind='bar')
    st.pyplot()

    # Heatmap
    st.subheader("Correlation Heatmap")
    sns.heatmap(df.corr(numeric_only=True), annot=True)
    st.pyplot()
