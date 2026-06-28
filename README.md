# Student Performance EDA Dashboard

This repository contains the deliverables for the **Student Academic Performance Exploratory Data Analysis (EDA)** project. The analysis examines student attributes, habits, and demographics to identify what factors most strongly influence final exam scores (`Final_Score`).

## Project Objective
The goal is to load a synthetic student performance dataset, clean the data (handle missing cells and duplicates), calculate descriptive statistics, perform correlation analysis, and visualize relationships to uncover key academic insights. All findings are compiled into an interactive Jupyter Notebook and a presentation-ready PDF report.

---

## Deliverables & File Directory

- **[student_performance.csv](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/student_performance.csv)**: The generated dataset containing 203 records with synthetic student academic and lifestyle data (including missing values and duplicates to demonstrate cleaning).
- **[student_eda.ipynb](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/student_eda.ipynb)**: A fully documented, pre-run Jupyter Notebook featuring data loading, cleaning, statistics, 5 key visualizations, correlation analysis, and insights.
- **[student_performance_report.pdf](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/student_performance_report.pdf)**: A publication-quality, 7-page PDF report including summary tables, embedded charts, and strategic conclusions.
- **[plots/](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/plots/)**: Directory containing the high-resolution visualization images:
  - [1_final_score_histogram.png](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/plots/1_final_score_histogram.png)
  - [2_gender_average_scores.png](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/plots/2_gender_average_scores.png)
  - [3_study_hours_vs_final_score.png](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/plots/3_study_hours_vs_final_score.png)
  - [4_attendance_vs_final_score.png](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/plots/4_attendance_vs_final_score.png)
  - [5_correlation_heatmap.png](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/plots/5_correlation_heatmap.png)
- **[generate_data.py](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/generate_data.py)**: Python script used to generate the dataset.
- **[create_notebook.py](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/create_notebook.py)**: Python script used to construct the Jupyter notebook skeleton.
- **[generate_pdf.py](file:///home/vishwaa/dev/Personal/Jeya-Internship/Exploratory%20Data%20Analysis%20%28EDA%29%20Project/generate_pdf.py)**: Python script that formats and builds the final PDF report.

---

## Dataset Description
The dataset contains **203 rows** and **8 columns**:
- `Student_ID`: Unique alphanumeric identifier (STU001 to STU200, plus duplicates).
- `Gender`: Student gender (`Male` / `Female`).
- `Study_Hours`: Weekly study hours (continuous numerical).
- `Attendance`: Semester attendance percentage (continuous numerical).
- `Sleep_Hours`: Daily sleep hours (continuous numerical).
- `Previous_Score`: Score in previous examinations (continuous numerical).
- `Internet_Access`: Home internet connectivity (`Yes` / `No`).
- `Final_Score`: Score on final examination (continuous numerical, target variable).

---

## Installation & Setup

1. **Clone or Navigate to the Workspace Directory**:
   ```bash
   cd "/home/vishwaa/dev/Personal/Jeya-Internship/Exploratory Data Analysis (EDA) Project"
   ```

2. **Activate the Virtual Environment**:
   ```bash
   source .venv/bin/activate
   ```

3. **(Optional) Run Scripts**:
   - Regenerate the data: `python generate_data.py`
   - Re-execute the Jupyter notebook: `jupyter nbconvert --to notebook --execute --inplace student_eda.ipynb`
   - Regenerate the PDF: `python generate_pdf.py`

4. **Launch Jupyter Notebook**:
   ```bash
   jupyter notebook
   ```
   Open `student_eda.ipynb` in the browser.

---

## Summary of Analytical Insights

1. **Strong Impact of Previous Performance**: A student's previous examination score holds the strongest correlation to their final score (r = 0.66). Early identification of low-performing students can help provide targeted support.
2. **Crucial Role of Study Hours**: Weekly study time is a major positive predictor of final grades (r = 0.63). Dedicating 10-15+ hours weekly results in a marked improvement in scores.
3. **Attendance is Essential**: Binned boxplot analysis shows that students with attendance >= 95% consistently achieve high final scores with minimal variance, whereas students with attendance < 75% show significantly lower average scores and high failure risk.
4. **Sleep Influences Exam Outcome**: Daily sleep hours exhibit a moderate positive correlation (r = 0.38) with final results, highlighting the importance of rest and healthy lifestyles.
5. **No Gender Disparity**: The difference in average final score between female and male cohorts is less than 0.5% (67.5 vs 67.2), proving gender is not a key indicator of exam outcomes.
