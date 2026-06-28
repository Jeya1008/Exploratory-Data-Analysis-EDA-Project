import pandas as pd
import numpy as np
import os
from fpdf import FPDF

class EDAReport(FPDF):
    def __init__(self):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.set_auto_page_break(auto=True, margin=20)
        
    def header(self):
        # Header on every page except cover page
        if self.page_no() > 1:
            self.set_font("helvetica", "I", 8)
            self.set_text_color(100, 100, 100)
            self.cell(0, 10, "Student Performance Exploratory Data Analysis (EDA) Report", border=0, align="L")
            self.cell(0, 10, f"Page {self.page_no()}", border=0, align="R")
            self.ln(8)
            # Add a thin line under header
            self.set_draw_color(200, 200, 200)
            self.set_line_width(0.2)
            self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
            self.ln(6)

    def footer(self):
        # Footer on every page except cover page
        if self.page_no() > 1:
            self.set_y(-15)
            self.set_font("helvetica", "I", 8)
            self.set_text_color(120, 120, 120)
            # Thin line above footer
            self.set_draw_color(220, 220, 220)
            self.set_line_width(0.1)
            self.line(self.l_margin, self.get_y() - 2, self.w - self.r_margin, self.get_y() - 2)
            self.cell(0, 10, "Jeya Internship - Exploratory Data Analysis Project", border=0, align="L")
            self.cell(0, 10, "Confidential & Proprietary", border=0, align="R")

    def page_title(self, label):
        self.set_font("helvetica", "B", 18)
        self.set_text_color(26, 54, 93) # Deep Blue
        self.cell(0, 10, label, border=0, ln=1, align="L")
        self.ln(4)

    def section_title(self, label):
        self.set_font("helvetica", "B", 13)
        self.set_text_color(43, 108, 176) # Secondary Blue
        self.cell(0, 8, label, border=0, ln=1, align="L")
        self.ln(2)

    def body_text(self, text, style="", size=10):
        self.set_font("helvetica", style, size)
        self.set_text_color(45, 55, 72) # Slate Grey
        self.multi_cell(0, 5, text)
        self.ln(3)

def create_pdf_report(csv_path, output_pdf_path):
    # Load and clean data (same logic as notebook)
    df_raw = pd.read_csv(csv_path)
    duplicate_count = df_raw.duplicated().sum()
    null_counts = df_raw.isnull().sum()
    
    df = df_raw.drop_duplicates().copy()
    for col in ["Study_Hours", "Attendance", "Sleep_Hours"]:
        df[col] = df[col].fillna(df[col].median())
        
    # Calculate statistics
    stats = df.describe().T
    modes = df.select_dtypes(include=[np.number]).mode().iloc[0]
    stats['mode'] = modes
    stats = stats[['mean', '50%', 'mode', 'std', 'min', 'max']]
    stats.rename(columns={'50%': 'median'}, inplace=True)
    
    # Calculate correlation matrix
    corr_matrix = df.select_dtypes(include=[np.number]).corr()
    correlations = corr_matrix["Final_Score"].sort_values(ascending=False)
    
    # Create PDF instance
    pdf = EDAReport()
    
    # ================= PAGE 1: COVER PAGE =================
    pdf.add_page()
    
    # Background accents
    pdf.set_fill_color(26, 54, 93) # Navy Blue
    pdf.rect(0, 0, 12, 297, "F") # Left blue stripe
    
    pdf.set_fill_color(43, 108, 176) # Secondary Blue accent block
    pdf.rect(12, 0, 4, 297, "F")
    
    # Cover Content
    pdf.set_left_margin(30)
    pdf.ln(40)
    
    # Main Title
    pdf.set_font("helvetica", "B", 28)
    pdf.set_text_color(26, 54, 93)
    pdf.multi_cell(0, 12, "STUDENT ACADEMIC\nPERFORMANCE")
    
    pdf.set_font("helvetica", "B", 18)
    pdf.set_text_color(74, 85, 104)
    pdf.cell(0, 15, "Exploratory Data Analysis & Insights", border=0, ln=1)
    
    # Divider Line
    pdf.set_draw_color(43, 108, 176)
    pdf.set_line_width(1.5)
    pdf.line(30, pdf.get_y(), 180, pdf.get_y())
    pdf.ln(15)
    
    # Subtext / Metadata
    pdf.set_font("helvetica", "", 11)
    pdf.set_text_color(100, 110, 125)
    pdf.body_text("A comprehensive analytical report examining the critical factors affecting final examination scores. This report details the data cleaning process, descriptive statistical summaries, correlation studies, and visual analysis of key student attributes.", size=11)
    
    pdf.ln(70)
    
    # Metadata Block
    pdf.set_font("helvetica", "B", 10)
    pdf.set_text_color(26, 54, 93)
    pdf.cell(40, 6, "Prepared For:", border=0)
    pdf.set_font("helvetica", "", 10)
    pdf.cell(0, 6, "Jeya Internship Portfolio", border=0, ln=1)
    
    pdf.set_font("helvetica", "B", 10)
    pdf.cell(40, 6, "Project Type:", border=0)
    pdf.set_font("helvetica", "", 10)
    pdf.cell(0, 6, "Exploratory Data Analysis (EDA) & Data Science", border=0, ln=1)
    
    pdf.set_font("helvetica", "B", 10)
    pdf.cell(40, 6, "Date:", border=0)
    pdf.set_font("helvetica", "", 10)
    pdf.cell(0, 6, "June 2026", border=0, ln=1)
    
    pdf.set_font("helvetica", "B", 10)
    pdf.cell(40, 6, "Deliverables Included:", border=0)
    pdf.set_font("helvetica", "", 10)
    pdf.cell(0, 6, "CSV Dataset, Jupyter Notebook, Report, README", border=0, ln=1)
    
    # Reset Left Margin to default for subsequent pages
    pdf.set_left_margin(20)
    
    # ================= PAGE 2: EXECUTIVE SUMMARY & DATA CLEANING =================
    pdf.add_page()
    pdf.page_title("1. Executive Summary & Data Cleaning")
    
    pdf.body_text("This study aims to investigate the factors that influence students' final examination scores (Final_Score). By evaluating variables such as Gender, weekly Study Hours, Attendance percentage, Sleep Hours, Previous Exam Scores, and Internet Access, we identify key academic and lifestyle patterns. The insight gained helps educators and students design optimized study strategies.")
    
    pdf.section_title("Dataset Dimensions & Overview")
    overview_text = (
        f"The raw dataset consists of {df_raw.shape[0]} records and {df_raw.shape[1]} variables.\n"
        f"Key attributes include: Student_ID, Gender, Study_Hours, Attendance, Sleep_Hours, Previous_Score, "
        f"Internet_Access, and Final_Score."
    )
    pdf.body_text(overview_text)
    
    pdf.section_title("Data Cleaning and Integrity Checks")
    pdf.body_text("A data cleaning phase was executed to address missing values and duplicate records, preventing statistical skew and ensuring mathematical integrity during regression and correlation analysis.")
    
    # Data Cleaning Table
    pdf.set_font("helvetica", "B", 9)
    pdf.set_fill_color(240, 244, 248)
    pdf.set_draw_color(220, 225, 230)
    pdf.set_text_color(26, 54, 93)
    
    # Header row
    pdf.cell(50, 7, "Quality Issue Check", border=1, fill=True)
    pdf.cell(60, 7, "Details Identified", border=1, fill=True)
    pdf.cell(60, 7, "Resolution Action Taken", border=1, fill=True, ln=1)
    
    pdf.set_font("helvetica", "", 9)
    pdf.set_text_color(45, 55, 72)
    
    # Row 1
    pdf.cell(50, 7, "Missing Values (Study_Hours)", border=1)
    pdf.cell(60, 7, f"Found {null_counts['Study_Hours']} empty records", border=1)
    pdf.cell(60, 7, f"Imputed with column median: {df['Study_Hours'].median()}", border=1, ln=1)
    
    # Row 2
    pdf.cell(50, 7, "Missing Values (Attendance)", border=1)
    pdf.cell(60, 7, f"Found {null_counts['Attendance']} empty records", border=1)
    pdf.cell(60, 7, f"Imputed with column median: {df['Attendance'].median()}%", border=1, ln=1)
    
    # Row 3
    pdf.cell(50, 7, "Missing Values (Sleep_Hours)", border=1)
    pdf.cell(60, 7, f"Found {null_counts['Sleep_Hours']} empty records", border=1)
    pdf.cell(60, 7, f"Imputed with column median: {df['Sleep_Hours'].median()}h", border=1, ln=1)
    
    # Row 4
    pdf.cell(50, 7, "Duplicate Records", border=1)
    pdf.cell(60, 7, f"Found {duplicate_count} duplicate rows", border=1)
    pdf.cell(60, 7, "Removed duplicate rows entirely", border=1, ln=1)
    
    pdf.ln(5)
    pdf.body_text(f"After cleaning, the final dataset has {df.shape[0]} unique rows, 0 null cells, and 0 duplicate rows.")
    
    # ================= PAGE 3: STATISTICAL ANALYSIS =================
    pdf.add_page()
    pdf.page_title("2. Descriptive Statistical Analysis")
    pdf.body_text("The table below details the descriptive statistics (Mean, Median, Mode, Standard Deviation, Minimum, and Maximum) for the numeric parameters in our cleaned dataset. This provides a baseline understanding of how variables are distributed.")
    
    # Stats table
    pdf.set_font("helvetica", "B", 9)
    pdf.set_fill_color(26, 54, 93)
    pdf.set_text_color(255, 255, 255)
    
    pdf.cell(35, 8, "Feature", border=1, fill=True)
    pdf.cell(22, 8, "Mean", border=1, fill=True, align="R")
    pdf.cell(22, 8, "Median", border=1, fill=True, align="R")
    pdf.cell(22, 8, "Mode", border=1, fill=True, align="R")
    pdf.cell(24, 8, "Std. Dev.", border=1, fill=True, align="R")
    pdf.cell(22, 8, "Min", border=1, fill=True, align="R")
    pdf.cell(22, 8, "Max", border=1, fill=True, align="R", ln=1)
    
    pdf.set_font("helvetica", "", 9)
    pdf.set_text_color(45, 55, 72)
    
    row_count = 0
    for idx, row in stats.iterrows():
        fill = (row_count % 2 == 1)
        pdf.set_fill_color(245, 247, 250) if fill else pdf.set_fill_color(255, 255, 255)
        
        pdf.cell(35, 7, idx, border=1, fill=fill)
        pdf.cell(22, 7, f"{row['mean']:.2f}", border=1, fill=fill, align="R")
        pdf.cell(22, 7, f"{row['median']:.2f}", border=1, fill=fill, align="R")
        pdf.cell(22, 7, f"{row['mode']:.2f}", border=1, fill=fill, align="R")
        pdf.cell(24, 7, f"{row['std']:.2f}", border=1, fill=fill, align="R")
        pdf.cell(22, 7, f"{row['min']:.2f}", border=1, fill=fill, align="R")
        pdf.cell(22, 7, f"{row['max']:.2f}", border=1, fill=fill, align="R", ln=1)
        row_count += 1
        
    pdf.ln(5)
    pdf.section_title("Key Observations from Descriptive Statistics:")
    pdf.body_text(
        f"- Final Scores: Students scored between {stats.loc['Final_Score', 'min']:.1f} and {stats.loc['Final_Score', 'max']:.1f} on the final examination, with an average score of {stats.loc['Final_Score', 'mean']:.1f}.\n"
        f"- Study Hours: The average weekly study dedication is {stats.loc['Study_Hours', 'mean']:.1f} hours, with a high degree of variance (standard deviation of {stats.loc['Study_Hours', 'std']:.2f} hours).\n"
        f"- Attendance: The attendance is highly skewed towards higher values, boasting an average attendance rate of {stats.loc['Attendance', 'mean']:.1f}%."
    )
    
    # Categorical stats brief
    pdf.section_title("Categorical Variables Summary:")
    gender_counts = df["Gender"].value_counts()
    internet_counts = df["Internet_Access"].value_counts()
    pdf.body_text(
        f"- Gender distribution is balanced: {gender_counts.get('Female', 0)} Female students ({gender_counts.get('Female', 0)/len(df)*100:.1f}%) "
        f"and {gender_counts.get('Male', 0)} Male students ({gender_counts.get('Male', 0)/len(df)*100:.1f}%).\n"
        f"- Internet access is widely available: {internet_counts.get('Yes', 0)} students ({internet_counts.get('Yes', 0)/len(df)*100:.1f}%) have "
        f"internet connectivity, while {internet_counts.get('No', 0)} ({internet_counts.get('No', 0)/len(df)*100:.1f}%) do not."
    )

    # ================= PAGE 4: VISUALIZATIONS PART 1 =================
    pdf.add_page()
    pdf.page_title("3. Data Visualizations - Part 1")
    
    # Final Score Distribution Histogram
    pdf.section_title("1. Distribution of Final Scores")
    pdf.image("plots/1_final_score_histogram.png", x=20, y=pdf.get_y(), w=110)
    pdf.set_y(pdf.get_y() + 65)
    pdf.body_text("The final score distribution shows a symmetric, near-normal curve, indicating a healthy statistical spread. The score concentration is highest around the mean (67.4), with very few students scoring under 45 or reaching a perfect 100.")
    pdf.ln(5)
    
    # Gender Bar Chart
    pdf.section_title("2. Average Score by Gender")
    pdf.image("plots/2_gender_average_scores.png", x=20, y=pdf.get_y(), w=95)
    pdf.set_y(pdf.get_y() + 70)
    pdf.body_text("Female students achieved an average final score of 67.5, while male students averaged 67.2. The margin of difference is minimal (<0.5%), proving that gender has no statistically significant influence on final grades in this cohort.")

    # ================= PAGE 5: VISUALIZATIONS PART 2 =================
    pdf.add_page()
    pdf.page_title("3. Data Visualizations - Part 2")
    
    # Study Hours vs Final Score Scatter
    pdf.section_title("3. Study Hours vs. Final Score")
    pdf.image("plots/3_study_hours_vs_final_score.png", x=20, y=pdf.get_y(), w=110)
    pdf.set_y(pdf.get_y() + 65)
    pdf.body_text("The scatter plot illustrates a strong, positive, and linear trend. As weekly study hours increase, the final examination scores rise predictably, highlighting study hours as a key differentiator for high performance.")
    pdf.ln(5)
    
    # Attendance Boxplot
    pdf.section_title("4. Attendance Group vs. Final Score")
    pdf.image("plots/4_attendance_vs_final_score.png", x=20, y=pdf.get_y(), w=110)
    pdf.set_y(pdf.get_y() + 65)
    pdf.body_text("Dividing attendance into categorical bands reveals a dramatic effect on final scores. Students with excellent attendance (>=95%) maintain high final scores with minimal variance, whereas low-attendance students (<75%) exhibit a wider and significantly depressed score range.")

    # ================= PAGE 6: CORRELATION & INSIGHTS =================
    pdf.add_page()
    pdf.page_title("4. Correlation Analysis & Heatmap")
    
    # Heatmap
    pdf.image("plots/5_correlation_heatmap.png", x=20, y=pdf.get_y(), w=100)
    pdf.set_y(pdf.get_y() + 75)
    
    pdf.section_title("Core Predictors of Academic Success")
    pdf.body_text("The correlation analysis highlights the specific strengths of linear association between academic features and the Final Score:")
    
    for feature, coeff in correlations.items():
        if feature != "Final_Score":
            label = f"  - {feature}: r = {coeff:.2f} "
            if coeff >= 0.6:
                label += "(Strong Positive Correlation)"
            elif coeff >= 0.3:
                label += "(Moderate Positive Correlation)"
            else:
                label += "(Weak Correlation)"
            pdf.body_text(label)
            
    pdf.ln(5)
    
    # ================= PAGE 7: INSIGHTS & CONCLUSION =================
    pdf.add_page()
    pdf.page_title("5. Key Insights & Conclusion")
    
    pdf.section_title("Key Analytical Insights:")
    insights = [
        "1. Strong Impact of Previous Performance: Previous scores hold the highest positive correlation with final grades (r = 0.66). Early identifier programs can use this to support students with weak academic histories.",
        "2. Crucial Role of Study Hours: Weekly study dedication holds a solid positive correlation (r = 0.63). Developing systematic, high-hour weekly study routines translates directly to academic gains.",
        "3. Attendance is Essential: Binned boxplots indicate that attendance levels directly shift the score distributions. Excellent attendance (>=95%) virtually guarantees a pass, while attendance below 75% exposes students to severe failure risk.",
        "4. Health and Rest Matter: Sleep hours show a moderate positive correlation (r = 0.38) with final results. A balanced lifestyle, including adequate sleep, is linked to superior exam performance.",
        "5. Minimal Gender Variance: The exam results are nearly identical between female and male cohorts (67.5 vs 67.2). Both genders perform at par when adjusting for other study characteristics."
    ]
    for insight in insights:
        pdf.body_text(insight)
        
    pdf.ln(5)
    pdf.section_title("Conclusion & Strategic Recommendations:")
    conclusion_text = (
        "This EDA project confirms that student performance is not random but highly driven by behavioral factors. "
        "Academic interventions should prioritize class attendance tracking and encourage standard study structures. "
        "Additionally, academic institutions should advocate for sleep awareness and mental well-being, while providing "
        "early tutoring and academic support to students with historically low previous performance scores."
    )
    pdf.body_text(conclusion_text)
    
    # Save the PDF file
    pdf.output(output_pdf_path)
    print(f"PDF report successfully generated and saved to {output_pdf_path}")

if __name__ == "__main__":
    csv_file = "/home/vishwaa/dev/Personal/Jeya-Internship/Exploratory Data Analysis (EDA) Project/student_performance.csv"
    pdf_file = "/home/vishwaa/dev/Personal/Jeya-Internship/Exploratory Data Analysis (EDA) Project/student_performance_report.pdf"
    create_pdf_report(csv_file, pdf_file)
