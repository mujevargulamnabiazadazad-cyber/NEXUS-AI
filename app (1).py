
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="NEXUS AI",
    page_icon="🌐",
    layout="wide"
)

df = pd.read_csv("NEXUS_AI_Cleaned_Data.csv")
df = df.sort_values("Year")

st.title("🌐 NEXUS AI")
st.subheader("Intelligent Data Analytics Platform")

st.markdown("### India Population Analysis")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Latest Population", f"{df['Population'].iloc[-1]:,.0f}")

with col2:
    st.metric("Earliest Population", f"{df['Population'].iloc[0]:,.0f}")

with col3:
    st.metric("Total Records", len(df))

st.markdown("### Population Growth Trend")

fig = px.line(
    df,
    x="Year",
    y="Population",
    title="India Population Over Time",
    markers=True
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("### Population Data")
st.dataframe(df, use_container_width=True)

st.success("NEXUS AI Dashboard Loaded Successfully!")
