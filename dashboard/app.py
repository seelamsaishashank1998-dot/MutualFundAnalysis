import os

import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="Mutual Fund Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Mutual Fund Analysis Dashboard")

st.write("Welcome to the Mutual Fund Analysis Dashboard!")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Analysis",
    [
        "Overview",
        "AUM Growth",
        "SIP Trend",
        "Category Analysis",
        "Investor Demographics",
        "NAV Correlation",
        "Sector Allocation"
    ]
)

if page == "Overview":
    st.header("📊 Dashboard Overview")

    st.write("""
Welcome to the Mutual Fund Analysis Dashboard.

This dashboard contains:

- AUM Growth
- SIP Trends
- Category Analysis
- Investor Demographics
- NAV Correlation
- Sector Allocation
""")

if page == "AUM Growth":
    st.header("📈 AUM Growth Analysis")

    st.subheader("AUM Growth")

    image = Image.open("reports/aum_growth.png")
    st.image(image, width="stretch")

    st.success("SBI Mutual Fund maintained the highest AUM from 2022–2025.")
    
if page == "SIP Trend":
    st.header("📈 SIP Trend")

    image = Image.open("reports/sip_amount_boxplot.png")
    st.image(image, width="stretch")

    st.success("SIP inflows increased steadily over the years.")
    
if page == "Category Analysis":
    st.header("📊 Category Analysis")

    image = Image.open("reports/category_heatmap.png")
    st.image(image, width="stretch")

    st.success("Equity-oriented categories attracted the highest inflows.")

if page == "Investor Demographics":
    st.header("👥 Investor Demographics")


    st.subheader("Age Group Distribution")
    image = Image.open("reports/age_group_distribution.png")
    st.image(image, width="stretch")

    st.subheader("Gender Distribution")
    image = Image.open("reports/gender_distribution.png")
    st.image(image, width="stretch")

    st.subheader("State Distribution")
    image = Image.open("reports/state_distribution.png")
    st.image(image, width="stretch")

    st.success("Most investors belong to the young and middle-aged groups, with participation concentrated in major Indian states.")
if page == "NAV Correlation":
    st.header("📈 NAV Correlation")

    image = Image.open("reports/nav_correlation.png")
    st.image(image, width="stretch")

    st.success("Selected equity mutual funds show strong positive return correlations.")
if page == "Sector Allocation":
    st.header("🥧 Sector Allocation")

    image = Image.open("reports/sector_allocation_donut.png")
    st.image(image, width="stretch")

    st.success("Portfolio holdings are diversified across multiple sectors.")