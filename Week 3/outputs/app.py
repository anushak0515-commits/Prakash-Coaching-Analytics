
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Prakash Coaching Centre - Week 3",
    page_icon="📊",
    layout="wide"
)

# File paths
BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
OUTPUT = BASE / "Week 2" / "outputs"

# Load datasets
students = pd.read_csv(DATA / "p124_students (1).csv")
batches = pd.read_csv(DATA / "p124_batches (1).csv")
scores = pd.read_csv(DATA / "p124_test_scores (1).csv")

# Connect student and batch information
students = students.merge(
    batches,
    on="batch_id",
    how="left"
)

# Connect test scores with students
performance = scores.merge(
    students,
    on="student_id",
    how="left"
)

# Dashboard heading
st.title("📊 Prakash Coaching Centre")
st.subheader("Student Performance Dashboard")
st.caption("Week 3 | Interactive Dashboard")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

batch_options = ["All Batches"] + sorted(
    performance["batch_name"].dropna().unique().tolist()
)

subject_options = ["All Subjects"] + sorted(
    performance["subject"].dropna().unique().tolist()
)

selected_batch = st.sidebar.selectbox(
    "Select Batch",
    batch_options
)

selected_subject = st.sidebar.selectbox(
    "Select Subject",
    subject_options
)

# Apply filters
filtered = performance.copy()

if selected_batch != "All Batches":
    filtered = filtered[
        filtered["batch_name"] == selected_batch
    ]

if selected_subject != "All Subjects":
    filtered = filtered[
        filtered["subject"] == selected_subject
    ]

# KPI metrics
st.header("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Students Analysed",
    filtered["student_id"].nunique()
)

col2.metric(
    "Average Marks",
    round(filtered["marks"].mean(), 2)
)

col3.metric(
    "Tests Analysed",
    len(filtered)
)

st.caption(
    "KPI definitions: Students Analysed = unique students in the selection; "
    "Average Marks = mean marks scored; Tests Analysed = number of test records."
)

st.divider()

# Batch performance chart
st.header("1. Batch-wise Performance")

batch_summary = (
    filtered.groupby("batch_name")["marks"]
    .mean()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(9, 4))
ax.bar(
    batch_summary["batch_name"],
    batch_summary["marks"]
)
ax.set_xlabel("Batch")
ax.set_ylabel("Average Marks")
ax.set_title("Average Marks by Batch")
ax.tick_params(axis="x", rotation=25)
st.pyplot(fig)
plt.close(fig)

# Subject performance chart
st.header("2. Subject-wise Performance")

subject_summary = (
    filtered.groupby("subject")["marks"]
    .mean()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(
    subject_summary["subject"],
    subject_summary["marks"]
)
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_title("Average Marks by Subject")
st.pyplot(fig)
plt.close(fig)

# Monthly performance trend
st.header("3. Monthly Performance Trend")

filtered["month"] = pd.to_datetime(
    filtered["test_date"]
).dt.to_period("M").astype(str)

monthly_summary = (
    filtered.groupby("month")["marks"]
    .mean()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(
    monthly_summary["month"],
    monthly_summary["marks"],
    marker="o"
)
ax.set_xlabel("Month")
ax.set_ylabel("Average Marks")
ax.set_title("Monthly Test Performance")
ax.tick_params(axis="x", rotation=25)
st.pyplot(fig)
plt.close(fig)

# Student performance table
st.header("4. Student Performance Details")

student_summary = (
    filtered.groupby(
        ["student_id", "student_name", "batch_name"]
    )
    .agg(
        average_marks=("marks", "mean"),
        total_tests=("marks", "count")
    )
    .reset_index()
    .sort_values("average_marks", ascending=False)
)

st.dataframe(
    student_summary,
    use_container_width=True
)

# Key insights
st.header("Key Insights")

if not filtered.empty:
    st.write(
        f"- Number of students analysed: "
        f"{filtered['student_id'].nunique()}"
    )
    st.write(
        f"- Average marks in the selected data: "
        f"{filtered['marks'].mean():.2f}"
    )
    st.write(
        f"- Highest mark recorded: {filtered['marks'].max()}"
    )
    st.write(
        f"- Lowest mark recorded: {filtered['marks'].min()}"
    )
else:
    st.warning("No records found for the selected filters.")

# Footer
st.caption("Prepared for Prakash Coaching Centre | Week 3")
