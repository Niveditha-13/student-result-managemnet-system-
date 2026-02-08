# Student Result Management System with Roll Number and SGPA

roll_numbers = []
names = []
subject_details = []   # subject, marks, credits, grade, grade point
sgpas = []
results = []

# Function to calculate grade and grade point
def get_grade_and_point(marks):
    if marks >= 90:
        return "A", 10
    elif marks >= 75:
        return "B", 8
    elif marks >= 60:
        return "C", 6
    elif marks >= 40:
        return "D", 4
    else:
        return "F", 0

# Function to add student
def add_student():
    roll = input("Enter roll number: ")

    if roll in roll_numbers:
        print("Roll number already exists!\n")
        return

    name = input("Enter student name: ")
    n = int(input("Enter number of subjects: "))

    subjects = []
    total_credits = 0
    total_points = 0
    passed = True

    for i in range(n):
        sub = input(f"Enter subject {i+1} name: ")
        marks = int(input(f"Enter marks for {sub}: "))
        credits = int(input(f"Enter credits for {sub}: "))

        grade, point = get_grade_and_point(marks)

        subjects.append((sub, marks, credits, grade, point))

        total_credits += credits
        total_points += point * credits

        if marks < 40:
            passed = False

    sgpa = total_points / total_credits

    result = "PASS" if passed else "FAIL"

    roll_numbers.append(roll)
    names.append(name)
    subject_details.append(subjects)
    sgpas.append(sgpa)
    results.append(result)

    print("Student record added successfully!\n")

# Function to display all students
def display_all_students():
    if len(roll_numbers) == 0:
        print("No student records found.\n")
        return

    print("\n----- ALL STUDENT RESULTS -----")
    for i in range(len(roll_numbers)):
        print("\nRoll No :", roll_numbers[i])
        print("Name    :", names[i])
        print("Subject | Marks | Credits | Grade | GP")

        for sub, m, c, g, p in subject_details[i]:
            print(f"{sub} | {m} | {c} | {g} | {p}")

        print("SGPA   :", round(sgpas[i], 2))
        print("Result :", results[i])
        print("------------------------------")

# Function to search student by roll number
def search_student():
    roll = input("Enter roll number to search: ")

    if roll not in roll_numbers:
        print("Student not found!\n")
        return

    index = roll_numbers.index(roll)

    print("\n----- STUDENT RESULT -----")
    print("Roll No :", roll_numbers[index])
    print("Name    :", names[index])
    print("Subject | Marks | Credits | Grade | GP")

    for sub, m, c, g, p in subject_details[index]:
        print(f"{sub} | {m} | {c} | {g} | {p}")

    print("SGPA   :", round(sgpas[index], 2))
    print("Result :", results[index])
    print("--------------------------")

# Main menu
while True:
    print("\n----- MENU -----")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by Roll Number")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        display_all_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.")
