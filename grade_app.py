import pandas as pd
import streamlit as st


def get_grade(marks: float) -> str:
    if marks >= 90:
        return "A"
    if marks >= 80:
        return "B"
    if marks >= 70:
        return "C"
    if marks >= 60:
        return "D"
    return "E"


st.set_page_config(page_title="Student Grade Manager", layout="centered")
st.title("Student Grade Manager")

# Store list of (name, marks, grade) tuples across reruns
if "students" not in st.session_state:
    st.session_state.students = []

# Equivalent of add_student()
with st.form("add_student_form", clear_on_submit=True):
    st.subheader("Add Student")
    col1, col2 = st.columns([2, 1])
    with col1:
        name_input = st.text_input("Enter student's name")
    with col2:
        marks = st.number_input(
            "Enter marks (0-100)", min_value=0.0, max_value=100.0, step=0.5, format="%.1f"
        )

    if st.form_submit_button("Add Student"):
        name = name_input.strip()
        if not name:
            st.error("Name cannot be empty.")
        elif any(student[0].casefold() == name.casefold() for student in st.session_state.students):
            st.error("A student with that name already exists. Enter a different name.")
        else:
            st.session_state.students.append((name, marks, get_grade(marks)))
            st.success(f"Added {name}.")

# Equivalent of show_students()
st.subheader("Student Records")
if not st.session_state.students:
    st.info("No students have been added yet.")
else:
    df = pd.DataFrame(st.session_state.students, columns=["Name", "Marks", "Grade"])
    st.dataframe(
        df.style.format({"Marks": "{:.1f}"}),
        use_container_width=True,
        hide_index=True,
    )

    all_marks = [student[1] for student in st.session_state.students]
    m1, m2, m3 = st.columns(3)
    m1.metric("Class Average", f"{sum(all_marks) / len(all_marks):.2f}")
    m2.metric("Highest Mark", f"{max(all_marks):.2f}")
    m3.metric("Lowest Mark", f"{min(all_marks):.2f}")

    if st.button("Clear All Students"):
        st.session_state.students = []
        st.rerun()