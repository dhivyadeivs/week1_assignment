def get_grade(marks):
	if marks >= 90:
		return "A"
	if marks >= 80:
		return "B"
	if marks >= 70:
		return "C"
	if marks >= 60:
		return "D"
	return "E"


def add_student(students):
	while True:
		name = input("Enter student's name: ").strip()
		if not name:
			print("Name cannot be empty.")
			continue
		if any(student[0].lower() == name.lower() for student in students):
			print(f"{name} already exists. Please enter a unique name.")
			continue
		break

	while True:
		try:
			marks = float(input(f"Enter marks for {name} (0-100): "))
			if 0 <= marks <= 100:
				break
			print("Marks must be between 0 and 100.")
		except ValueError:
			print("Please enter a valid number.")

	students.append((name, marks, get_grade(marks)))
	print(f"Added {name}.")

	while True:
		try:
			marks = float(input(f"Enter marks for {name} (0-100): "))
			if 0 <= marks <= 100:
				break
			print("Marks must be between 0 and 100.")
		except ValueError:
			print("Please enter a valid number.")

	students.append((name, marks, get_grade(marks)))
	print(f"Added {name}.")


def show_students(students):
	if not students:
		print("No students have been added yet.")
		return

	name_width = max(len("Name"), *(len(student[0]) for student in students))
	print(f"\n{'Name':<{name_width}} | {'Marks':>5} | Grade")
	print(f"{'-' * name_width}-+------+-----")
	for name, marks, grade in students:
		print(f"{name:<{name_width}} | {marks:>5.1f} | {grade}")

	marks = [student[1] for student in students]
	print(f"Class average: {sum(marks) / len(marks):.2f}")
	print(f"Highest mark: {max(marks):.2f}")
	print(f"Lowest mark: {min(marks):.2f}")


def main():
	students = []

	while True:
		print("\nMenu: add, show, quit")
		choice = input("Choose an option: ").strip().lower()
		if choice == "add":
			add_student(students)
		elif choice == "show":
			show_students(students)
		elif choice == "quit":
			break
		else:
			print("Invalid choice. Enter add, show, or quit.")


if __name__ == "__main__":
	main()
