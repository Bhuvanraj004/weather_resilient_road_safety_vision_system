import streamlit as st
import pandas as pd
import pyodbc
import folium
from streamlit_folium import folium_static
import plotly.express as px

st.set_page_config(page_title="Municipality Road Dashboard", layout="wide")

# -----------------------------
# Azure SQL Connection
# -----------------------------
def get_db_connection():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=pothole-server.database.windows.net;"
        "DATABASE=pothole_geotag;"
        "UID=pothole-server;"
        "PWD=Bhuvanraj@123;"
        "Encrypt=yes;"
        "TrustServerCertificate=no;"
        "Connection Timeout=30;"
    )

# -----------------------------
# Load Data from Azure SQL
# -----------------------------
@st.cache_data
def load_data():
    conn = get_db_connection()
    query = "SELECT * FROM road_defects"
    df = pd.read_sql(query, conn)
    conn.close()
    return df

data = load_data()

# Sidebar
st.sidebar.title("🏙️ Municipality Dashboard")
menu = st.sidebar.radio(
    "Navigation", 
    ["Overview", "Live Map", "Severity Analysis", "Maintenance", "Reports"]
)

# ---------------- OVERVIEW ----------------
if menu == "Overview":
    st.title("📊 Road Safety Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Defects", len(data))
    col2.metric("Severe", len(data[data["severity"]=="Severe"]))
    col3.metric("Medium", len(data[data["severity"]=="Medium"]))
    col4.metric("Low", len(data[data["severity"]=="Low"]))

    fig = px.bar(data, x="severity", title="Severity Distribution")
    st.plotly_chart(fig, use_container_width=True)

# ---------------- LIVE MAP ----------------
elif menu == "Live Map":
    st.title("🗺️ Live Road Defect Map")

    m = folium.Map(location=[10.94, 78.10], zoom_start=12)

    for _, row in data.iterrows():
        color = "red" if row["severity"]=="Severe" else "orange" if row["severity"]=="Medium" else "green"
        folium.Marker(
            [row["latitude"], row["longitude"]],
            popup=f"{row['object']} | {row['severity']} | {row['risk_index']}",
            icon=folium.Icon(color=color)
        ).add_to(m)

    folium_static(m)

# ---------------- SEVERITY ----------------
elif menu == "Severity Analysis":
    st.title("⚠️ Risk & Severity Analysis")

    fig = px.pie(data, names="severity", title="Severity Levels")
    st.plotly_chart(fig)

    st.dataframe(data[["object","severity","risk_index","timestamp"]])

# ---------------- MAINTENANCE ----------------
elif menu == "Maintenance":
    st.title("🛠️ Maintenance Tracking")

    st.dataframe(data[["object","severity","status","timestamp"]])

    team = st.selectbox("Assign Worker", ["Team A", "Team B", "Team C"])
    if st.button("Assign Task"):
        st.success(f"Task assigned to {team}")

# ---------------- REPORTS ----------------
elif menu == "Reports":
    st.title("📄 Reports & Export")

    st.download_button("Download CSV", data.to_csv(index=False), "road_report.csv")
