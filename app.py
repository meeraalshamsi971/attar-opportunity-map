import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="ATHAR Opportunity Map",
    page_icon="🌴",
    layout="wide"
)

st.title("ATHAR | أثر")
st.subheader("Opportunity Map — Al Dhafra")
st.write("From seasonal visitors to sustainable opportunities.")

st.warning(
    "Early prototype: all figures are simulated "
    "and do not represent verified market research."
)

data = pd.DataFrame({
    "Business Opportunity": [
        "Heritage Tours",
        "Local Food Experiences",
        "Desert Camping Services",
        "Traditional Handicrafts",
        "Farm Experiences",
        "Photography Services"
    ],
    "Visitor Demand": [92, 85, 88, 72, 81, 75],
    "Competition": [30, 55, 60, 25, 35, 45],
    "Year-round Potential": [80, 85, 60, 75, 82, 70],
    "Estimated Startup Cost": [
        10000, 15000, 25000, 5000, 18000, 8000
    ]
})

st.sidebar.header("Find Your Opportunity")

budget = st.sidebar.slider(
    "Available Budget (AED)",
    5000, 50000, 20000, 1000
)

demand_weight = st.sidebar.slider(
    "Importance of Visitor Demand",
    0, 100, 50
) / 100

remaining = 1 - demand_weight

data["Opportunity Score"] = (
    data["Visitor Demand"] * demand_weight
    + (100 - data["Competition"]) * remaining * 0.5
    + data["Year-round Potential"] * remaining * 0.5
).round(1)

filtered = data[
    data["Estimated Startup Cost"] <= budget
].sort_values("Opportunity Score", ascending=False)

if filtered.empty:
    st.info("No opportunities match your budget.")
    st.stop()

col1, col2, col3 = st.columns(3)

col1.metric("Available Opportunities", len(filtered))
col2.metric(
    "Highest Opportunity Score",
    filtered["Opportunity Score"].max()
)
col3.metric("Selected Budget", f"AED {budget:,}")

st.divider()

st.header("Recommended Business Opportunities")

best = filtered.iloc[0]

st.success(
    f"Top recommendation: "
    f"{best['Business Opportunity']}"
)

st.dataframe(filtered, hide_index=True)

fig = px.bar(
    filtered,
    x="Opportunity Score",
    y="Business Opportunity",
    orientation="h",
    color="Opportunity Score",
    color_continuous_scale="Greens",
    title="Business Opportunity Ranking"
)

st.plotly_chart(fig, use_container_width=True)

st.header("Opportunity Analysis")

fig2 = px.scatter(
    filtered,
    x="Competition",
    y="Visitor Demand",
    size="Year-round Potential",
    color="Business Opportunity",
    hover_data=["Estimated Startup Cost"],
    title="Demand vs Competition"
)

st.plotly_chart(fig2, use_container_width=True)

st.header("Community Impact")

st.write("""
ATHAR aims to help local youth identify business
opportunities, reduce entrepreneurial uncertainty,
and create sustainable economic value beyond
the Liwa festival season.
""")

st.caption(
    "Team ATHAR | Tatweer Hackathon 2026 | Community Track"
)
