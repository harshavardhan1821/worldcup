import streamlit as st
import pandas as pd
import plotly.express as px

# Page settings
st.set_page_config(
    page_title="Cricket World Cup Dashboard",
    layout="wide"
)

# Title
st.title("🏏 Cricket World Cup 2025 Dashboard")

# Load dataset
df = pd.read_csv("worldcup2025.csv")

# Show dataset
st.subheader("📊 Match Dataset")
st.dataframe(df)

# Team Wins Chart
st.subheader("🏆 Team Wins")

wins = df["Winner"].value_counts().reset_index()
wins.columns = ["Team", "Wins"]

fig = px.bar(
    wins,
    x="Team",
    y="Wins",
    text="Wins",
    title="Matches Won by Teams"
)

st.plotly_chart(fig, use_container_width=True)

# Runs Analysis
st.subheader("📈 Runs Scored in Matches")

fig2 = px.line(
    df,
    x="Match",
    y="Runs",
    markers=True,
    color="Winner",
    title="Runs Scored Match-wise"
)

st.plotly_chart(fig2, use_container_width=True)

# Top Scorers
st.subheader("🔥 Top Scorers")

top_scorers = df.groupby("Top_Scorer")["Runs"].sum().reset_index()

fig3 = px.pie(
    top_scorers,
    names="Top_Scorer",
    values="Runs",
    title="Runs Contribution by Players"
)

st.plotly_chart(fig3, use_container_width=True)

# Sidebar Filter
st.sidebar.title("Filter")

selected_team = st.sidebar.selectbox(
    "Select Team",
    df["Winner"].unique()
)

filtered_df = df[df["Winner"] == selected_team]

st.subheader(f"📌 Matches Won by {selected_team}")
st.dataframe(filtered_df)
