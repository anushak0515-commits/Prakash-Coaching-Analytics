Prakash Coaching Centre

Week 2 – Exploratory Data Analysis Report

1. Project Overview

The objective of Week 2 is to perform Exploratory Data Analysis (EDA) on student learning interactions to understand engagement, course completion and academic performance.

2. Dataset Overview

- Interaction records: 2,044
- Unique students: 500
- Unique courses: 15
- Total columns after merging: 15
- Duplicate records: 0

The interaction and student datasets were successfully merged using student_id.

3. Data Quality Findings

Missing values:

- Quiz scores: 234
- Ratings: 442
- Other columns: 0

No duplicate rows were identified.

Missing quiz scores and ratings were retained rather than incorrectly replaced with zero.

4. Key Performance Indicators

| KPI                    | Result |
| ---------------------- | -----: |
| Total interactions     |  2,044 |
| Unique students        |    500 |
| Unique courses         |     15 |
| Completion rate        | 57.39% |
| Average quiz score     |  62.90 |
| Average completion     | 78.00% |
| Average learning hours |  20.44 |

5. Course Performance Insights

- Highest average quiz score: CRS-001 (67.84).
- Lowest average quiz score: CRS-012 (54.61).
- Highest completion rate: CRS-003 (78.57%).
- Lowest completion rate: CRS-012 (34.56%).

CRS-012 requires further investigation because it has both the lowest average quiz score and completion rate.

6. Student Profile Insights

- Analytics Track achieved the highest average quiz score of 64.72.
- Career Switcher had 99 unique students.
- Data Analyst Track had 123 unique students.
- Analytics Track recorded an average completion of 80.12%.

7. Visualizations Created

1. Course-wise Completion Rate
1. Course-wise Average Quiz Score
1. Profile-wise Average Quiz Score
1. Monthly Interaction Activity Trend

1. Recommendations

1. Investigate the low completion rate in CRS-012.
1. Review learning materials and assessment difficulty in lower-performing courses.
1. Encourage students to complete pending assessments.
1. Monitor student engagement and course activity regularly.
1. Improve the collection of quiz ratings and feedback.

1. Data Limitations

The available datasets do not contain coaching batch identifiers, subject names or attendance records.

Course IDs are available, but course names are not available in the interaction dataset.

Therefore, batch-wise and subject-wise performance cannot be reliably calculated from the current data.

The enrollment dataset was kept separate because its student IDs did not match the student master dataset.

10. Conclusion

The Week 2 analysis successfully identified student engagement patterns, course completion rates and performance differences across courses and student profiles.

Four visualizations and supporting CSV reports were generated using Python, Pandas and Matplotlib.

Further analysis will require verified batch, subject and attendance data to fulfil the remaining coaching-centre-specific dashboard requirements.

Week 2 – Prakash Coaching Centre
Data Analysis and Insights Report

1. Project Overview
   The objective was to analyse student attendance and test performance across all six batches of Prakash Coaching Centre.

2. Dataset Overview

- Students analysed: 210
- Test-score records: 3,780
- Batches covered: 6
- Subjects: English, Maths and Science

3. Batch-wise Performance

- Highest average: Class 9 A – 69.54
- Lowest average: Class 8 B – 64.07
- All six batches were included in the analysis.

4. Subject-wise Performance

- Maths: 66.91
- English: 66.87
- Science: 66.61

Maths had the highest average, while Science had the lowest average.

5. Monthly Performance Trend
   The overall average test marks increased from 62.82 in June to 70.24 in November.

This is a cohort-level trend and does not prove that every individual student improved.

6. Student Performance

- 11 students had an average below 50%.
- These records can help identify students who may benefit from additional academic support.
- Top performers and students needing support were identified.

7. Attendance Data Quality

- Original attendance records: 1,260
- Exact duplicate records removed: 28
- Cleaned attendance records: 1,232
- No negative attendance values or attended classes exceeding classes held were found.
- Some students still have multiple July records. These require clarification, so July attendance results are provisional.

8. Visualisations
   Four Matplotlib charts were created:
1. Batch-wise performance
1. Subject-wise performance
1. Monthly test performance
1. Student performance distribution

1. Dashboard
   A Streamlit dashboard was created with:

- All six batches
- Batch and subject filters
- Four performance charts
- Top student analysis
- Students needing academic support

10. Conclusion
    The analysis provides an overview of student performance across all six batches. The dashboard helps compare batches, subjects and monthly test averages. Attendance data quality issues were also identified and documented for further validation.

Tools Used: Python, Pandas, Matplotlib, Streamlit and PowerShell.
