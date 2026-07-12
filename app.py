import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Sales Forecasting Dashboard")

df = pd.read_csv(
    "stores_sales_forecasting.csv",
    encoding="latin1"
)

df["Order Date"] = pd.to_datetime(df["Order Date"])

page = st.sidebar.selectbox(
    "Select Page",
    [
        "Sales Overview",
        "Forecast Explorer",
        "Anomaly Report",
        "Demand Segments"
    ]
)

if page == "Sales Overview":

    st.title("Sales Overview Dashboard")

    df["Year"] = df["Order Date"].dt.year

    year_sales = df.groupby("Year")["Sales"].sum()

    st.subheader("Total Sales by Year")
    st.bar_chart(year_sales)

    monthly_sales = df.groupby(
        pd.Grouper(key="Order Date", freq="M")
    )["Sales"].sum()

    st.subheader("Monthly Sales Trend")
    st.line_chart(monthly_sales)

    region = st.selectbox(
        "Select Region",
        df["Region"].unique()
    )

    filtered = df[df["Region"] == region]

    st.subheader("Sales by Selected Region")
    st.write(filtered[["Region","Sales"]].head())


elif page == "Forecast Explorer":

    st.title("Forecast Explorer")

    option = st.selectbox(
        "Forecast By",
        ["Furniture","West","East"]
    )

    horizon = st.slider(
        "Forecast Horizon (Months)",
        1,
        3,
        3
    )

    st.write("Selected:", option)
    st.write("Forecast Horizon:", horizon)

    st.subheader("Model Performance")

    st.write("Best Model: SARIMA")
    st.write("MAE: 4232.81")
    st.write("RMSE: 5080.78")


elif page == "Anomaly Report":

    st.title("Anomaly Report")

    st.write(
        "Detected anomalies from Z-Score and Isolation Forest analysis."
    )

    st.info(
        "Insert anomaly chart screenshot/output here if required."
    )


elif page == "Demand Segments":

    st.title("Demand Segments")

    cluster_data = pd.DataFrame({
        "Region":[
            "Central",
            "South",
            "East",
            "West"
        ],
        "Cluster":[
            0,
            0,
            1,
            1
        ]
    })

    st.subheader("Cluster Table")

    st.dataframe(cluster_data)