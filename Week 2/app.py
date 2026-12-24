
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(
    page_title="Prakash Coaching Centre",
    page_icon="🏫",
    layout="wide"
)

OUTPUT = Path("Week 2/outputs")

# Load data
batch = pd.read_csv(OUTPUT / "batch_performance.csv")
subject = pd.read_csv(OUTPUT / "subject_performance.csv")
monthly = pd.read_csv(OUTPUT / "monthly_performance.csv")
students = pd.read_csv(OUTPUT / "student_performance.csv")
batch_subject = pd.read_csv(OUTPUT / "batch_subject_performance.csv")

# Dashboard heading
st.title("🏫 Prakash Coaching Centre")
st.subheader("Student Performance Dashboard")
st.caption("Week 2 | Academic Performance Analysis")

# Filters
st.sidebar.header("Dashboard Filters")

batch_options = ["All Batches"] + sorted(batch["batch_name"].unique().tolist())
selected_batch = st.sidebar.selectbox("Select Batch", batch_options)

subject_options = ["All Subjects"] + sorted(subject["subject"].unique().tolist())
selected_subject = st.sidebar.selectbox("Select Subject", subject_options)

# Apply filters
filtered_batch = batch.copy()
filtered_subject = batch_subject.copy()
filtered_students = students.copy()

if selected_batch != "All Batches":
    filtered_batch = filtered_batch[
        filtered_batch["batch_name"] == selected_batch
    ]
    filtered_subject = filtered_subject[
        filtered_subject["batch_name"] == selected_batch
    ]
    filtered_students = filtered_students[
        filtered_students["batch_name"] == selected_batch
    ]

if selected_subject != "All Subjects":
    filtered_subject = filtered_subject[
        filtered_subject["subject"] == selected_subject
    ]

# KPI metrics
st.header("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Batches Covered", batch["batch_name"].nunique())
col2.metric("Students Analysed", students["student_id"].nunique())
col3.metric(
    "Average Marks",
    round(filtered_batch["average_marks"].mean(), 2)
)

st.divider()

# Chart 1: Batch performance
st.header("1. Batch-wise Performance")

fig, ax = plt.subplots(figsize=(9, 4))
ax.bar(
    filtered_batch["batch_name"],
    filtered_batch["average_marks"]
)
ax.set_ylabel("Average Marks")
ax.set_xlabel("Batch")
ax.tick_params(axis="x", rotation=25)
st.pyplot(fig)
plt.close(fig)

# Chart 2: Subject performance
st.header("2. Subject-wise Performance")

fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(
    filtered_subject["subject"],
    filtered_subject["average_marks"]
)
ax.set_ylabel("Average Marks")
st.pyplot(fig)
plt.close(fig)

# Chart 3: Monthly performance
st.header("3. Monthly Test Performance Trend")

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(
    monthly["month"],
    monthly["average_marks"],
    marker="o"
)
ax.set_ylabel("Average Marks")
ax.tick_params(axis="x", rotation=25)
st.pyplot(fig)
plt.close(fig)

# Chart 4: Student performance distribution
st.header("4. Student Performance Distribution")

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(
    filtered_students["average_percentage"],
    bins=10,
    edgecolor="black"
)
ax.set_xlabel("Average Percentage")
ax.set_ylabel("Number of Students")
st.pyplot(fig)
plt.close(fig)

# Student performance tables
st.header("Student Performance Details")

st.subheader("Top 10 Students")
st.dataframe(
    filtered_students.sort_values(
        "average_percentage", ascending=False
    ).head(10),
    use_container_width=True
)

st.subheader("Students Needing Academic Support (Below 50%)")
support = filtered_students[
    filtered_students["average_percentage"] < 50
]
st.dataframe(support, use_container_width=True)

# Subject detail
st.header("Batch-wise Subject Analysis")
st.dataframe(filtered_subject, use_container_width=True)

# Written insights
st.header("Key Insights")

st.write("""
- All six batches are included in the performance analysis.
- Class 9 A recorded the highest average batch performance.
- Class 8 B recorded the lowest average batch performance.
- English, Maths and Science performance can be compared across batches.
- Eleven students were identified below the 50% screening threshold.
- Monthly test averages show an upward trend from June to November.
""")

st.info(
    "Attendance data has a July duplication issue. "
    "Attendance KPIs require validation before being reported."
)

st.caption("Prepared for Prakash Coaching Centre | Week 2")
