import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from ml_model import predict_performance

st.set_page_config(page_title="AI Student Analytics", page_icon="📊", layout="wide")

st.title("🎓 AI Student Performance Analytics")
st.write("Student Performance Analysis System")
st.markdown("""
<style>
.stApp {
    background-color: #F5F7FA;
}
h1 {
    color: #1E3A5F;
}
</style>
""", unsafe_allow_html=True)

if "students" not in st.session_state:
    st.session_state.students = [
        {"Name": "Rahul", "Roll No": "101", "Marks": 85, "Attendance": 90},
        {"Name": "Priya", "Roll No": "102", "Marks": 72, "Attendance": 80},
        {"Name": "Amit", "Roll No": "103", "Marks": 60, "Attendance": 75},
        {"Name": "Sneha", "Roll No": "104", "Marks": 92, "Attendance": 95},
    ]

menu = st.sidebar.selectbox(
    "Select Menu",
    ["Dashboard", "Add Student", "Student Analysis", "ML Prediction","About Project"]
)

df = pd.DataFrame(st.session_state.students)

if menu == "Dashboard":
    st.header("📊 Dashboard")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Students", len(df))
    col2.metric("Average Marks", f"{df['Marks'].mean():.1f}%")
    col3.metric("Average Attendance", f"{df['Attendance'].mean():.1f}%")

    st.subheader("Student Marks Graph")
    st.bar_chart(df.set_index("Name")["Marks"])

    st.subheader("Student Records")
    st.dataframe(df, use_container_width=True)

elif menu == "Add Student":
    st.header("➕ Add New Student")

    with st.form("student_form"):
        name = st.text_input("Student Name")
        roll = st.text_input("Roll Number")
        marks = st.number_input("Marks", min_value=0, max_value=100)
        attendance = st.number_input("Attendance (%)", min_value=0, max_value=100)

        submit = st.form_submit_button("Add Student")

        if submit:
            if not name.strip() or not roll.strip():
                st.error("Please enter student name and roll number.")
            elif roll.strip() in [s["Roll No"] for s in st.session_state.students]:
                st.error("This roll number already exists.")
            else:
                st.session_state.students.append({
                    "Name": name.strip(),
                    "Roll No": roll.strip(),
                    "Marks": marks,
                    "Attendance": attendance
                })
                st.success("Student added successfully!")

elif menu == "Student Analysis":
    st.header("📈 Student Performance Analysis")

    selected = st.selectbox("Select Student", df["Name"].tolist())
    student = df[df["Name"] == selected].iloc[0]

    st.write("**Student Name:**", student["Name"])
    st.write("**Marks:**", student["Marks"])
    st.write("**Attendance:**", student["Attendance"])

    if student["Marks"] >= 75:
        st.success("Good Performance")
    elif student["Marks"] >= 40:
        st.info("Average Performance")
    else:
        st.warning("Needs Improvement")

    st.subheader("Marks and Attendance")
    st.bar_chart(
        pd.DataFrame({
            "Percentage": [student["Marks"], student["Attendance"]]
        }, index=["Marks", "Attendance"])
    )

elif menu == "ML Prediction":
    st.header("🤖 Machine Learning Prediction")

    st.write("Predict student performance using ML model.")

    attendance = st.number_input(
        "Enter Attendance (%)",
        min_value=0,
        max_value=100,
        value=85
    )

    previous_marks = st.number_input(
        "Enter Previous Marks",
        min_value=0,
        max_value=100,
        value=75
    )

    if st.button("Predict Performance"):
        result = predict_performance(attendance, previous_marks)
        st.success(f"Predicted Marks: {result}%")
elif menu == "About Project":
    st.header("ℹ️ About Project")

    st.subheader("AI Student Performance Analytics System")

    st.write("""
    This project is designed to analyze student academic performance.

    It uses student marks and attendance to understand
    student performance and predict future marks.
    """)

    st.subheader("Project Features")
    st.write("1. Student Dashboard")
    st.write("2. Add New Student")
    st.write("3. Student Performance Analysis")
    st.write("4. Machine Learning Prediction")

    st.subheader("Technologies Used")
    st.write("Python, Streamlit, Pandas, Matplotlib, Scikit-learn")

    st.subheader("Machine Learning Algorithm")
    st.write("Linear Regression")

    st.subheader("Developed By")
    st.write("Tanuja Randive")