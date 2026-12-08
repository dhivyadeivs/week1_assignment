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

# Initialize session state
if "students" not in st.session_state:
    st.session_state.students = []

# Sidebar menu matching your CLI options: add, show, reset/quit
st.sidebar.header("Menu")
choice = st.sidebar.radio(
    "Choose an option:",
    options=["Add Student", "Show Students", "Reset / Quit"],
)

# 1. ADD OPTION
if choice == "Add Student":
    st.subheader("Add Student")
    with st.form("add_student_form", clear_on_submit=True):
        name_input = st.text_input("Enter student's name")
        marks = st.number_input(
            "Enter marks (0-100)",
            min_value=0.0,
            max_value=100.0,
            step=0.5,
            format="%.1f",
        )

        if st.form_submit_button("Add"):
            name = name_input.strip()
            if not name:
                st.error("Name cannot be empty.")
            elif any(
                student[0].casefold() == name.casefold()
                for student in st.session_state.students
            ):
                st.error(
                    "A student with that name already exists. Enter a different name."
                )
            else:
                st.session_state.students.append((name, marks, get_grade(marks)))
                st.success(f"Added {name} (Grade: {get_grade(marks)}).")

# 2. SHOW OPTION
elif choice == "Show Students":
    st.subheader("Student Records")
    if not st.session_state.students:
        st.info("No students have been added yet.")
    else:
        df = pd.DataFrame(
            st.session_state.students, columns=["Name", "Marks", "Grade"]
        )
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

# 3. RESET / QUIT OPTION
elif choice == "Reset / Quit":
    st.subheader("Reset or Quit Session")
    st.write(f"Currently storing **{len(st.session_state.students)}** student record(s).")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Reset All Data", type="primary", use_container_width=True):
            st.session_state.students = []
            st.success("All student records have been cleared.")
    with col2:
        if st.button("Quit App", use_container_width=True):
            st.session_state.students = []
            st.warning("Session ended and data cleared. You may close this browser tab.")
            st.stop()