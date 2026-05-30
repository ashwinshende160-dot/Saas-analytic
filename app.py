import streamlit as st

from utils.data_loader import load_data
from utils.analytics import get_summary
from utils.charts import create_bar_chart
from utils.charts import create_line_chart

st.set_page_config(
    page_title="SaaS Analytics Platform",
    layout="wide"
)

st.title("📊 SaaS Analytics & Reporting Platform")

st.write(
    "Upload CSV or Excel file and view analytics instantly."
)

uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

use_sample_data = st.checkbox(
    "Use sample dataset",
    value=True,
    help="Load the built-in sample CSV so the app shows demo data immediately."
)

if uploaded_file:
    df = load_data(uploaded_file)
elif use_sample_data:
    df = load_data("data/sample_sales.csv")
    st.info("Using the built-in sample dataset. Upload your own file to analyze custom data.")
else:
    st.warning("Upload a CSV/Excel file or enable the sample dataset checkbox.")
    st.stop()

st.subheader("Dataset Preview")

st.dataframe(df)

st.subheader("Dataset Details")

col1, col2, col3 = st.columns(3)

col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])
col3.metric("Missing Values", df.isnull().sum().sum())

numeric_columns = df.select_dtypes(include="number").columns
st.write("Detected numeric columns:", list(numeric_columns))

if len(numeric_columns) > 0:

    selected_column = st.selectbox(
        "Select Numeric Column",
        numeric_columns
    )

    summary = get_summary(df, selected_column)

    st.subheader("Analytics Summary")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total", summary["Total"])
    c2.metric("Average", summary["Average"])
    c3.metric("Maximum", summary["Maximum"])
    c4.metric("Minimum", summary["Minimum"])

    st.subheader("Bar Chart")

    bar_fig = create_bar_chart(
        df,
        selected_column
    )

    st.pyplot(bar_fig)

    st.subheader("Line Chart")

    line_fig = create_line_chart(
        df,
        selected_column
    )

    st.pyplot(line_fig)

    st.subheader("Statistical Summary")

    st.dataframe(
        df[numeric_columns].describe()
    )

else:
    st.warning(
        "No numeric columns found."
    )
    st.write("Available columns in the uploaded file:", list(df.columns))