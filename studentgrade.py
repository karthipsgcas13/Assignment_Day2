students = []

# Function to calculate grade based on marks
def get_grade(mark):
    if mark >= 90:
        return 'A'
    elif mark >= 80:
        return 'B'
    elif mark >= 70:
        return 'C'
    elif mark >= 60:
        return 'D'
    else:
        return 'E'

# Function to add student details
def add_student():
    try:
        name = input("Enter student name: ").strip()
        if not name.isalpha():
            raise ValueError("Name must contain only letters.")

        mark = float(input("Enter student mark: "))
        if mark < 0 or mark > 100:
            print("Mark must be between 0 and 100.")
            return

        students.append({
            'name': name,
            'mark': mark,
            'grade': get_grade(mark)
        })
        print("Student added successfully!")
    except ValueError:
        print("Invalid input. Please enter a valid name and mark.")

# Function to display all students and their grades

def show_students():
    if not students:
        print("No students found.")
        return

    print("----------------------------------")
    print(f"{'Name':<20}{'Mark':<10}{'Grade':<10}")
    print("----------------------------------")

    marks = []
    for student in students:
        print(f"{student['name']:<20}{student['mark']:<10}{student['grade']:<10}")
        marks.append(student['mark'])

    print("----------------------------------")
    print(f"Average Mark: {sum(marks) / len(marks):.2f}")
    print(f"Highest Mark: {max(marks)}")
    print(f"Lowest Mark: {min(marks)}")

#Main program loop
    
while True:
    print("\n-------- Student Grade Management System --------")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == '1':
        add_student()
    elif choice == '2':
        show_students()
    elif choice == '3':
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")


            