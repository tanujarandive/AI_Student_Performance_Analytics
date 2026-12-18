import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AI Student Analytics",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI Student Performance Analytics")

menu = st.sidebar.selectbox(
    "Navigation",
    ["Dashboard", "Add Student", "Student Analysis", "About Project"]
)

if "students" not in st.session_state:
    st.session_state.students = []

if menu == "Dashboard":

    st.subheader("Student Dashboard")
    st.metric("Total Students", len(st.session_state.students))

    if st.session_state.students:
        df = pd.DataFrame(st.session_state.students)
        st.metric("Average Marks", f"{df['Marks'].mean():.2f}%")
        st.metric("Average Attendance", f"{df['Attendance'].mean():.2f}%")
    else:
        st.info("Please add student details first.")

elif menu == "Add Student":

    st.subheader("Student Registration")

    with st.form("student_form"):
        name = st.text_input("Student Name")
        roll = st.text_input("Roll Number")
        marks = st.number_input("Marks", 0, 100)
        attendance = st.number_input("Attendance (%)", 0, 100)

        submit = st.form_submit_button("Add Student")

        if submit:
            if name.strip() and roll.strip():
                st.session_state.students.append({
                    "Name": name,
                    "Roll Number": roll,
                    "Marks": marks,
                    "Attendance": attendance
                })
                st.success("Student Added Successfully!")
            else:
                st.warning("Please enter Name and Roll Number.")

elif menu == "Student Analysis":

    st.subheader("Student Performance Analysis")

    if st.session_state.students:
        df = pd.DataFrame(st.session_state.students)
        st.dataframe(df)
        st.bar_chart(df.set_index("Name")["Marks"])
    else:
        st.info("Add students to view analysis.")

else:
    st.subheader("About Project")
    st.write("Python based Student Performance Analytics System.")