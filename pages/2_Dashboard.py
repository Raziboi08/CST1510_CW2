# Which monitoring network has the highest average earthquake magnitude?
"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.earthquakes import EarthquakeAnalysis
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Earthquake dashboard")
conn = connect_database()
try:
    df = get_all_records(conn)
except Exception:
    conn.close()
    st.info("Run `python load_data.py` first to load the records.")
    st.stop()
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# choose what to look at
text_columns = ["network", "mag_type", "place", "time"]
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# headline numbers
c1, c2, c3 = st.columns(3)
analysis = EarthquakeAnalysis(df)
c1.metric("Rows", analysis.count())
c2.metric(f"Average {value}", round(analysis.average(value), 2))
c3.metric(f"Highest {value}", analysis.highest(value))

means = analysis.average_by("network", "magnitude").dropna()
if not means.empty:
    leaders = ", ".join(means.index[means == means.max()].astype(str))
    st.metric("Highest mean magnitude by network", f"{leaders} · {means.max():.2f}")
    st.caption("Based on the filtered records. Networks can report different numbers of earthquakes.")

# charts
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())
right.subheader(f"Average {value} per {category}")
right.bar_chart(analysis.average_by(category, value))

st.subheader(f"Every row: {value}")
st.line_chart(df.sort_values("time").set_index("time")[[value]])
