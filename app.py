import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Student Performance Analyzer",
    page_icon="📊",
    layout="wide"
)

# ----------------------------
# CUSTOM CSS
# ----------------------------
st.markdown("""
<style>
/* Main app background */
.stApp {
    background-color: #f5f7fb;
}

/* Main title */
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #1f2937;
    margin-bottom: 5px;
}

.sub-title {
    font-size: 18px;
    color: #6b7280;
    margin-bottom: 25px;
}

/* Section title */
.section-title {
    font-size: 24px;
    font-weight: 700;
    color: #111827;
    margin-top: 30px;
    margin-bottom: 15px;
}

/* Card style */
.card {
    background-color: white;
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.08);
    margin-bottom: 20px;
}

/* KPI card */
.kpi-card {
    background: white;
    padding: 20px;
    border-radius: 16px;
    text-align: center;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.08);
}

.kpi-title {
    font-size: 16px;
    color: #6b7280;
    margin-bottom: 8px;
}

.kpi-value {
    font-size: 30px;
    font-weight: 800;
    color: #111827;
}

/* Insight box */
.insight-box {
    background-color: #eef4ff;
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 10px;
    color: #1e3a8a;
    font-size: 16px;
}

/* Recommendation box */
.recommend-box {
    background-color: #ecfdf5;
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 10px;
    color: #065f46;
    font-size: 16px;
}

/* Student info */
.student-name {
    font-size: 22px;
    font-weight: 700;
    color: #111827;
}

.student-detail {
    font-size: 16px;
    color: #4b5563;
    margin: 4px 0;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# SAMPLE DATA
# ----------------------------
sample_data = {
    "Student": ["Aida", "Bek", "Cholpon", "Daniyar", "Elina",
                "Farida", "Aibek", "Madina", "Nursultan", "Amina",
                "Azamat", "Meerim", "Ruslan", "Nurai", "Timur"],
    "Hours_Studied": [10, 15, 8, 20, 18, 5, 12, 25, 7, 16, 11, 22, 9, 14, 19],
    "Tasks_Completed": [5, 7, 4, 10, 9, 2, 6, 12, 3, 8, 5, 11, 4, 7, 9],
    "Attendance": [80, 90, 70, 95, 92, 60, 85, 98, 65, 88, 82, 96, 72, 86, 91],
    "Score": [60, 75, 55, 88, 84, 40, 68, 95, 50, 78, 65, 90, 58, 74, 85]
}

# ----------------------------
# SIDEBAR
# ----------------------------
st.sidebar.header("Dashboard Controls")
use_sample_data = st.sidebar.checkbox("Use sample data", value=True)
uploaded_file = st.sidebar.file_uploader("Upload a CSV file", type=["csv"])

if use_sample_data:
    df = pd.DataFrame(sample_data)
elif uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    st.warning("Please use sample data or upload a CSV file.")
    st.stop()

# ----------------------------
# HEADER
# ----------------------------
st.markdown('<div class="main-title">📊 Student Performance Analyzer</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">A beginner-friendly analytics dashboard to explore student performance, identify trends, and generate simple recommendations.</div>',
    unsafe_allow_html=True
)

# ----------------------------
# KPI CARDS
# ----------------------------
st.markdown('<div class="section-title">Key Metrics</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Average Score</div>
        <div class="kpi-value">{df['Score'].mean():.1f}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Average Study Hours</div>
        <div class="kpi-value">{df['Hours_Studied'].mean():.1f}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Average Tasks Completed</div>
        <div class="kpi-value">{df['Tasks_Completed'].mean():.1f}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Average Attendance</div>
        <div class="kpi-value">{df['Attendance'].mean():.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

# ----------------------------
# DATASET
# ----------------------------
st.markdown('<div class="section-title">Student Dataset</div>', unsafe_allow_html=True)
st.markdown('<div class="card">', unsafe_allow_html=True)
st.dataframe(df, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# ----------------------------
# TOP AND LOWEST PERFORMERS
# ----------------------------
best_student = df.loc[df["Score"].idxmax()]
worst_student = df.loc[df["Score"].idxmin()]

st.markdown('<div class="section-title">Performance Highlights</div>', unsafe_allow_html=True)
col5, col6 = st.columns(2)

with col5:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🌟 Top Performer")
    st.markdown(f'<div class="student-name">{best_student["Student"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="student-detail">Score: {best_student["Score"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="student-detail">Hours Studied: {best_student["Hours_Studied"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="student-detail">Tasks Completed: {best_student["Tasks_Completed"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="student-detail">Attendance: {best_student["Attendance"]}%</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col6:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### ⚠️ Lowest Performer")
    st.markdown(f'<div class="student-name">{worst_student["Student"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="student-detail">Score: {worst_student["Score"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="student-detail">Hours Studied: {worst_student["Hours_Studied"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="student-detail">Tasks Completed: {worst_student["Tasks_Completed"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="student-detail">Attendance: {worst_student["Attendance"]}%</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ----------------------------
# CHARTS
# ----------------------------
st.markdown('<div class="section-title">Visual Analysis</div>', unsafe_allow_html=True)

col7, col8 = st.columns(2)

with col7:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    ax1.scatter(df["Hours_Studied"], df["Score"])
    ax1.set_xlabel("Hours Studied")
    ax1.set_ylabel("Score")
    ax1.set_title("Hours Studied vs Score")
    ax1.grid(True)
    st.pyplot(fig1)
    st.markdown('</div>', unsafe_allow_html=True)

with col8:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    ax2.scatter(df["Tasks_Completed"], df["Score"])
    ax2.set_xlabel("Tasks Completed")
    ax2.set_ylabel("Score")
    ax2.set_title("Tasks Completed vs Score")
    ax2.grid(True)
    st.pyplot(fig2)
    st.markdown('</div>', unsafe_allow_html=True)

# ----------------------------
# INSIGHTS
# ----------------------------
st.markdown('<div class="section-title">Insights</div>', unsafe_allow_html=True)

insights = []

hours_corr = df["Hours_Studied"].corr(df["Score"])
tasks_corr = df["Tasks_Completed"].corr(df["Score"])
attendance_corr = df["Attendance"].corr(df["Score"])

if hours_corr > 0.5:
    insights.append("There is a strong positive relationship between study hours and student scores.")
if tasks_corr > 0.5:
    insights.append("Students who complete more tasks tend to achieve better results.")
if attendance_corr > 0.5:
    insights.append("Attendance appears to have a positive influence on performance.")
if df["Score"].mean() < 70:
    insights.append("The overall average score is below 70, which may indicate a need for improvement support.")
if not insights:
    insights.append("No strong trends were detected in the current dataset.")

for insight in insights:
    st.markdown(f'<div class="insight-box">• {insight}</div>', unsafe_allow_html=True)

# ----------------------------
# RECOMMENDATIONS
# ----------------------------
st.markdown('<div class="section-title">Recommendations</div>', unsafe_allow_html=True)

recommendations = [
    "Monitor students with low attendance more closely.",
    "Encourage regular task completion to improve overall performance.",
    "Provide early academic support to low-performing students.",
    "Track study habits over time to better understand performance changes."
]

for rec in recommendations:
    st.markdown(f'<div class="recommend-box">• {rec}</div>', unsafe_allow_html=True)

# ----------------------------
# FOOTER
# ----------------------------
st.markdown("---")
st.caption("Built with Python, Pandas, Matplotlib, and Streamlit.")