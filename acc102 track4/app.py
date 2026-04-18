# app.py - Interactive GDP and Population Dashboard
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="GDP Dashboard", layout="wide")
st.title("Global GDP and Population Analysis")

@st.cache_data
def load_data():
    df = pd.read_csv('data/world_bank_clean.csv')
    return df

df = load_data()

st.sidebar.header("Select Year")
years = sorted(df['Year'].unique())
selected_year = st.sidebar.select_slider("Year", years, value=max(years))

df_year = df[df['Year'] == selected_year].copy()
df_sorted = df_year.sort_values('GDP', ascending=False)

st.subheader(f"GDP Ranking - {selected_year}")
fig = px.bar(df_sorted, x='Country', y='GDP', color='GDP', text='GDP')
fig.update_traces(texttemplate='%{text:.2e}', textposition='outside')
st.plotly_chart(fig)

st.subheader("Raw Data")
st.dataframe(df_year)
