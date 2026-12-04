import json
def add_student():
    while True:
        student_id = input("Enter Student ID: ").strip()

        if student_id == "":
            print("Student ID cannot be empty!")

        elif student_id in students:
            print("Student ID already exists!")

        else:
            break

    name = input("Enter Student Name: ").title()
    department = input("Enter Department: ").title()

    students[student_id] = {
        "name": name,
        "department": department
    }

    print("Student added successfully!")
courses = {}

def add_course():
    while True:
        course_code = input("Enter Course Code: ").strip().upper()

        if course_code == "":
            print("Course Code cannot be empty!")

        elif course_code in courses:
            print("Course Code already exists!")

        else:
            break

    title = input("Enter Course Title: ").title()

    while True:
        try:
            credit_hours = int(input("Enter Credit Hours: "))

            if credit_hours > 0:
                break
            else:
                print("Credit hours must be greater than zero!")

        except ValueError:
            print("Please enter a valid whole number!")

    courses[course_code] = {
        "title": title,
        "credit_hours": credit_hours
    }

    print("Course added successfully!")
def display_courses():
    if not courses:
        print("No courses available yet.")

    else:
        print("\n----- Registered Courses -----")

        for course_code, details in courses.items():
            print("Course Code:", course_code)
            print("Course Title:", details["title"])
            print("Credit Hours:", details["credit_hours"])
            print("------------------------------")

def register_course():
    student_id = input("Enter Student ID: ")

    if student_id not in students:
        print("Student not found!")
        return

    course_code = input("Enter Course Code: ").upper()

    if course_code not in courses:
        print("Course not found!")
        return

    semester = input("Enter Semester: ").title()

    while True:
      try:
        marks = float(input("Enter Marks (0-100): "))

        if 0 <= marks <= 100:
            break
        else:
            print("Marks must be between 0 and 100!")

      except ValueError:
        print("Please enter a valid number!")

    if marks < 0 or marks > 100:
        print("Invalid Marks! Enter marks between 0 and 100.")
        return

    if "registrations" not in students[student_id]:
        students[student_id]["registrations"] = {}

    if semester not in students[student_id]["registrations"]:
        students[student_id]["registrations"][semester] = {}

    if course_code in students[student_id]["registrations"][semester]:
        print("Course already registered in this semester!")

    else:
        students[student_id]["registrations"][semester][course_code] = {
            "marks": marks
        }

        print("Course registered successfully!")
def update_marks():
    student_id = input("Enter Student ID: ")

    if student_id not in students:
        print("Student not found!")
        return

    course_code = input("Enter Course Code: ").upper()
    semester = input("Enter Semester: ").title()

    if "registrations" not in students[student_id]:
        print("No course registrations found!")
        return

    if semester not in students[student_id]["registrations"]:
        print("Semester not found!")
        return

    if course_code not in students[student_id]["registrations"][semester]:
        print("Course not registered in this semester!")
        return

    while True:
      try:
        new_marks = float(input("Enter New Marks (0-100): "))

        if 0 <= new_marks <= 100:
            break
        else:
            print("Marks must be between 0 and 100!")

      except ValueError:
        print("Please enter a valid number!")

    if new_marks < 0 or new_marks > 100:
        print("Invalid Marks! Enter marks between 0 and 100.")
        return

    students[student_id]["registrations"][semester][course_code]["marks"] = new_marks

    print("Marks updated successfully!")

def calculate_grade(marks):

    if marks >= 85:
        return "A", 4.0

    elif marks >= 80:
        return "A-", 3.7

    elif marks >= 75:
        return "B+", 3.3

    elif marks >= 70:
        return "B", 3.0

    elif marks >= 65:
        return "B-", 2.7

    elif marks >= 61:
        return "C+", 2.3

    elif marks >= 58:
        return "C", 2.0

    elif marks >= 55:
        return "C-", 1.7

    elif marks >= 50:
        return "D", 1.0

    else:
        return "F", 0.0

def calculate_semester_gpa(student_id, semester):

    if student_id not in students:
        print("Student not found!")
        return None

    if "registrations" not in students[student_id]:
        print("No course registrations found!")
        return None

    if semester not in students[student_id]["registrations"]:
        print("Semester not found!")
        return None

    total_quality_points = 0
    total_credit_hours = 0

    for course_code, details in students[student_id]["registrations"][semester].items():

        marks = details["marks"]

        grade, grade_point = calculate_grade(marks)

        credit_hours = courses[course_code]["credit_hours"]

        total_quality_points += grade_point * credit_hours

        total_credit_hours += credit_hours

    if total_credit_hours == 0:
        return None

    gpa = total_quality_points / total_credit_hours

    return round(gpa, 2)

def calculate_cgpa(student_id):

    if student_id not in students:
        print("Student not found!")
        return None

    if "registrations" not in students[student_id]:
        print("No course registrations found!")
        return None

    total_quality_points = 0
    total_credit_hours = 0

    for semester, courses_data in students[student_id]["registrations"].items():

        for course_code, details in courses_data.items():

            marks = details["marks"]

            grade, grade_point = calculate_grade(marks)

            credit_hours = courses[course_code]["credit_hours"]

            total_quality_points += grade_point * credit_hours

            total_credit_hours += credit_hours

    if total_credit_hours == 0:
        return None

    cgpa = total_quality_points / total_credit_hours

    return round(cgpa, 2)

def generate_transcript():

    student_id = input("Enter Student ID: ")

    if student_id not in students:
        print("Student not found!")
        return

    student = students[student_id]

    print("\n====================================")
    print("          STUDENT TRANSCRIPT")
    print("====================================")

    print("Student ID:", student_id)
    print("Name:", student["name"])
    print("Department:", student["department"])

    if "registrations" not in student or not student["registrations"]:
        print("\nNo course registrations found!")
        return

    for semester, courses_data in student["registrations"].items():

        print("\nSemester:", semester)
        print("------------------------------------")

        for course_code, details in courses_data.items():

            marks = details["marks"]

            grade, grade_point = calculate_grade(marks)

            course_title = courses[course_code]["title"]
            credit_hours = courses[course_code]["credit_hours"]

            print("Course Code:", course_code)
            print("Course Title:", course_title)
            print("Credit Hours:", credit_hours)
            print("Marks:", marks)
            print("Grade:", grade)
            print("Grade Point:", grade_point)
            print("------------------------------------")

        semester_gpa = calculate_semester_gpa(student_id, semester)

        print("Semester GPA:", semester_gpa)

    overall_cgpa = calculate_cgpa(student_id)

    print("\n====================================")
    print("Overall CGPA:", overall_cgpa)
    print("====================================")

students = {}
def display_students():

    if not students:
        print("No students registered yet!")

    else:
        print("\n----- All Registered Students -----")

        for student_id, details in students.items():

            print("\nStudent ID:", student_id)
            print("Name:", details["name"])
            print("Department:", details["department"])

            cgpa = calculate_cgpa(student_id)

            if cgpa is not None:
                print("CGPA:", cgpa)
            else:
                print("CGPA: Not Available")

            print("----------------------------------")
def search_student():
    student_id = input("Enter Student ID: ")

    if student_id in students:
        details = students[student_id]

        print("\n----- Student Found -----")
        print("Student ID:", student_id)
        print("Name:", details["name"])
        print("Department:", details["department"])

        cgpa = calculate_cgpa(student_id)
        print("CGPA:", cgpa)

    else:
        print("Student not found!")
def delete_student():
    student_id = input("Enter Student ID to delete: ")

    if student_id in students:
        print("Student Name:", students[student_id]["name"])

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":
            del students[student_id]
            print("Student deleted successfully!")

        else:
            print("Deletion cancelled!")

    else:
        print("Student not found!") 
def delete_course():
    course_code = input("Enter Course Code to delete: ").upper()

    if course_code not in courses:
        print("Course not found!")
        return

    for student in students.values():
        for semester_courses in student["registrations"].values():
            if course_code in semester_courses:
                print("Cannot delete! Students are registered in this course.")
                return

    confirm = input("Are you sure you want to delete? (yes/no): ")

    if confirm.lower() == "yes":
        del courses[course_code]
        print("Course deleted successfully!")
    else:
        print("Deletion cancelled!")                           
def save_data():

    data = {
        "students": students,
        "courses": courses
    }

    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Data saved successfully!")


def load_data():

    global students, courses

    try:
        with open("data.json", "r") as file:
            data = json.load(file)

            students = data.get("students", {})
            courses = data.get("courses", {})

    except FileNotFoundError:
        students = {}
        courses = {}  
load_data()                          
while True:
    print("========================================")
    print("  STUDENT ACADEMIC MANAGEMENT SYSTEM")
    print("========================================")

    print("1. Add New Student ")
    print("2. Add New Course")
    print("3. Register Course and Enter Marks")
    print("4. Update Student Marks")
    print("5. Display All Courses")
    print("6. Generate Student Transcript")
    print("7. Display All Students and CGPA")
    print("8.Search Student by ID")
    print("9.Delete Student")
    print("10.Delete Course")
    print("0. Save and Exit")
    choice = int(input("Enter Your Choice: "))
    print("Your selected option is:", choice)
    if choice == 1:
        add_student()

    elif choice == 2:
        add_course()

    elif choice == 3:
        register_course()

    elif choice == 4:
        update_marks()

    elif choice == 5:
        display_courses()

    elif choice == 6:
        generate_transcript()

    elif choice == 7:
        display_students()
    elif choice==8:
        search_student() 
    elif choice==9:
        delete_student() 
    elif choice==10:
        delete_course()          

    elif choice == 0:
        save_data()
        print("Thank you for using Student Academic Management System!")
        break

    else:
        print("Invalid Choice! Please try again.")




      