Week 2 – Acceptance Criteria Check

Project:Prakash Coaching Centre – Student Performance Dashboard

Required Acceptance Criteria

\- Dashboard covers all 6 batches.

\- Dashboard includes charts for 4 KPIs.

Completed Work

\- Initial data audit and cleaning.

\- Exploratory data analysis.

\- Four supplementary EdTech visualizations.

\- KPI summary and written insights report.

Identified Gaps

\- No verified batch identifiers in the available datasets.

\- No batch-wise attendance records.

\- No coaching test-score or subject-wise marks data.

\- Four existing charts are not yet verified against the required coaching KPIs.

\- Six-batch dashboard coverage has not been demonstrated.

Action Required

Request the correct six-batch dataset and confirmation of the four required KPIs from the mentor or client.

Submission Decision

Not ready for final milestone submission.

The available work is supplementary and does not yet demonstrate that the six-batch acceptance criterion has been met.

Status: Acceptance check completed; missing data and dashboard validation remain pending.

Attendance Data Quality Investigation

Dataset Overview

- Original records: 1,260
- Unique students: 210
- Months covered: June to October 2026

Data Quality Findings

1. Found 28 pairs of exact duplicate attendance records.
2. All exact duplicates occurred in July 2026.
3. Removed 28 extra duplicate rows from the working dataset.
4. Cleaned dataset contains 1,232 records.
5. No missing values were identified in the attendance dataset.
6. No negative attendance values were found.
7. No records had classes attended greater than classes held.

July Attendance Issue

- Original July records: 420
- Records after exact duplicate removal: 392
- 182 students have two different July records.
- 28 students have one July record.

Conclusion

The attendance dataset requires further clarification for July.
The original dataset has been preserved.
The cleaned dataset is saved as attendance_cleaned.csv.

July attendance KPIs should not be treated as final until
the repeated records are verified.

Week 2 – Final Completion Checklist

Data Analysis

- [x] Analysed all 6 batches.
- [x] Analysed 210 students.
- [x] Analysed 3,780 test-score records.
- [x] Completed subject-wise performance analysis.
- [x] Completed monthly performance analysis.
- [x] Identified students who may need additional academic support.
- [x] Cleaned attendance data and documented remaining July data issues.

Visualisations

- [x] Created batch performance chart.
- [x] Created subject performance chart.
- [x] Created monthly performance chart.
- [x] Created student performance distribution chart.

Dashboard

- [x] Created Streamlit dashboard.
- [x] Verified all 6 batches appear in the batch filter.
- [x] Added batch and subject filters.
- [x] Added four charts.
- [x] Added student performance tables.

Documentation

- [x] Created Week 2 insights report.
- [x] Documented attendance data-quality findings.

Remaining Submission Items

- [ ] Verify dashboard filters and charts.
- [ ] Push project code to GitHub.
- [ ] Prepare and upload Week 2 submission evidence.
