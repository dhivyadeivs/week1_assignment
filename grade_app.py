import streamlit as st
import pandas as pd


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


def add_student_page():
    st.subheader("Add Student")
    with st.form("add_student_form", clear_on_submit=True):
        name = st.text_input("Enter student's name")
        marks = st.number_input(
            "Enter marks (0-100)", min_value=0.0, max_value=100.0, step=0.5
        )
        submitted = st.form_submit_button("Add Student")

        if submitted:
            clean_name = name.strip()
            if not clean_name:
                st.error("Name cannot be empty.")
            else:
                st.session_state.students.append(
                    {
                        "Name": clean_name,
                        "Marks": round(marks, 1),
                        "Grade": get_grade(marks),
                    }
                )
                st.success(f"Added {clean_name}.")


def show_students_page():
    st.subheader("Student Records")
    if not st.session_state.students:
        st.info("No students have been added yet.")
        return

    df = pd.DataFrame(st.session_state.students)

    # Summary metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Class Average", f"{df['Marks'].mean():.2f}")
    col2.metric("Highest Mark", f"{df['Marks'].max():.2f}")
    col3.metric("Lowest Mark", f"{df['Marks'].min():.2f}")

    # Student table
    st.table(df)


def reset_page():
    st.subheader("Reset Data")
    st.write("Clear all stored student records and start fresh.")
    if st.button("Clear All Students", type="primary"):
        st.session_state.students = []
        st.success("All student records cleared.")


def main():
    st.title("Student Grade Tracker")

    if "students" not in st.session_state:
        st.session_state.students = []

    # Sidebar Menu (replaces CLI input("Choose an option: "))
    choice = st.sidebar.radio(
        "Menu",
        options=["Add Student", "Show Students", "Reset / Quit"],
    )

    if choice == "Add Student":
        add_student_page()
    elif choice == "Show Students":
        show_students_page()
    elif choice == "Reset / Quit":
        reset_page()


if __name__ == "__main__":
    main()