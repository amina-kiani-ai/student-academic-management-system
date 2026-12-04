import os
import tkinter as tk
from tkinter import ttk, messagebox
import json

def read_project_data():

    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "data.json"
    )

    with open(file_path, "r") as file:
        return json.load(file)

# ==========================================
# COLOR THEME
# ==========================================

NAVY = "#14213D"
DARK_NAVY = "#0B1428"
GOLD = "#D4AF37"
WHITE = "#FFFFFF"
BG = "#F4F6FA"
TEXT = "#263248"
MUTED = "#68758A"


# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("Student Academic Management System")
root.geometry("1150x750")
root.minsize(1000, 650)
root.configure(bg=BG)


# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg=NAVY, height=85)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="ACADEMIC MANAGEMENT SYSTEM",
    font=("Segoe UI", 23, "bold"),
    bg=NAVY,
    fg=WHITE
).pack(side="left", padx=30, pady=20)

tk.Label(
    header,
    text="STUDENT PORTAL",
    font=("Segoe UI", 10, "bold"),
    bg=NAVY,
    fg=GOLD
).pack(side="right", padx=35)


# ==========================================
# MAIN LAYOUT
# ==========================================

main_frame = tk.Frame(root, bg=BG)
main_frame.pack(fill="both", expand=True)


# ==========================================
# SIDEBAR
# ==========================================

sidebar = tk.Frame(main_frame, bg=DARK_NAVY, width=245)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="DASHBOARD",
    font=("Segoe UI", 19, "bold"),
    bg=DARK_NAVY,
    fg=GOLD
).pack(pady=(40, 35))


# ==========================================
# BUTTON EFFECT FUNCTION
# ==========================================

def button_effect(button, normal_bg, hover_bg):

    button.bind(
        "<Enter>",
        lambda event: button.config(bg=hover_bg)
    )

    button.bind(
        "<Leave>",
        lambda event: button.config(bg=normal_bg)
    )

    button.bind(
        "<ButtonPress-1>",
        lambda event: button.config(relief="sunken", bd=4)
    )

    button.bind(
        "<ButtonRelease-1>",
        lambda event: button.config(relief="raised", bd=2)
    )


# ==========================================
# STUDENT MANAGEMENT FUNCTION
# ==========================================

def open_student_management():

    student_window = tk.Toplevel(root)
    student_window.title("Student Management")
    student_window.geometry("900x650")
    student_window.configure(bg=BG)
    student_window.resizable(True, True)

    # Load students
    def load_students():
      try:
        data = read_project_data()
        return data.get("students", {})

      except (FileNotFoundError, json.JSONDecodeError, OSError) as error:
        messagebox.showerror(
            "File Error",
            f"Could not load student records.\n{error}"
        )
        return {}
    # Save students without disturbing courses
    def save_students(students):

        try:
            data = read_project_data()

            data["students"] = students

            file_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "data.json"
            )

            with open(file_path, "w") as file:
                json.dump(data, file, indent=4)

            return True

        except (FileNotFoundError, json.JSONDecodeError, OSError) as error:

            messagebox.showerror(
                "File Error",
                f"Could not save student records.\n{error}"
            )

            return False

    # Heading
    tk.Label(
        student_window,
        text="STUDENT MANAGEMENT",
        font=("Segoe UI", 23, "bold"),
        bg=NAVY,
        fg=GOLD,
        pady=20
    ).pack(fill="x")

    tk.Label(
        student_window,
        text="Add, search, view and manage student records",
        font=("Segoe UI", 11),
        bg=BG,
        fg=MUTED
    ).pack(pady=10)

    # Input Frame
    input_frame = tk.Frame(student_window, bg=BG)
    input_frame.pack(pady=15)

    tk.Label(
        input_frame,
        text="Student ID",
        font=("Segoe UI", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).grid(row=0, column=0, padx=10, pady=8, sticky="w")

    id_entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 11),
        width=25,
        relief="solid",
        bd=1
    )
    id_entry.grid(row=0, column=1, padx=10, pady=8)

    tk.Label(
        input_frame,
        text="Student Name",
        font=("Segoe UI", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).grid(row=1, column=0, padx=10, pady=8, sticky="w")

    name_entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 11),
        width=25,
        relief="solid",
        bd=1
    )
    name_entry.grid(row=1, column=1, padx=10, pady=8)

    tk.Label(
        input_frame,
        text="Department",
        font=("Segoe UI", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).grid(row=2, column=0, padx=10, pady=8, sticky="w")

    dept_entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 11),
        width=25,
        relief="solid",
        bd=1
    )
    dept_entry.grid(row=2, column=1, padx=10, pady=8)

    # Student Table
    table_frame = tk.Frame(student_window, bg=BG)
    table_frame.pack(fill="both", expand=True, padx=25, pady=15)

    columns = ("ID", "Name", "Department")

    student_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=10
    )

    student_table.heading("ID", text="Student ID")
    student_table.heading("Name", text="Student Name")
    student_table.heading("Department", text="Department")

    student_table.column("ID", width=130, anchor="center")
    student_table.column("Name", width=250, anchor="center")
    student_table.column("Department", width=250, anchor="center")

    student_table.pack(fill="both", expand=True)

    # Display Students
    def display_students():

        for item in student_table.get_children():
            student_table.delete(item)

        students = load_students()

        for student_id, details in students.items():

            student_table.insert(
                "",
                "end",
                values=(
                    student_id,
                    details.get("name", ""),
                    details.get("department", "")
                )
            )

    # Add Student
    def add_student():

        student_id = id_entry.get().strip()
        name = name_entry.get().strip()
        department = dept_entry.get().strip()

        if not student_id or not name or not department:

            messagebox.showwarning(
                "Missing Information",
                "Please fill all fields.",
                parent=student_window
            )
            return

        students = load_students()

        if student_id in students:

            messagebox.showerror(
                "Duplicate ID",
                "This Student ID already exists.",
                parent=student_window
            )
            return

        students[student_id] = {
            "name": name,
            "department": department,
            "registrations": {}
        }

        if not save_students(students):
            return

        id_entry.delete(0, tk.END)
        name_entry.delete(0, tk.END)
        dept_entry.delete(0, tk.END)

        display_students()

        messagebox.showinfo(
            "Success",
            "Student added successfully!",
            parent=student_window
        )

    # Search Student
    def search_student():

        student_id = id_entry.get().strip()

        if not student_id:

            messagebox.showwarning(
                "Search",
                "Please enter Student ID.",
                parent=student_window
            )
            return

        students = load_students()

        for item in student_table.get_children():
            student_table.delete(item)

        if student_id in students:

            details = students[student_id]

            student_table.insert(
                "",
                "end",
                values=(
                    student_id,
                    details.get("name", ""),
                    details.get("department", "")
                )
            )

        else:

            messagebox.showinfo(
                "Not Found",
                "Student not found.",
                parent=student_window
            )

    # Delete Student
    def delete_student():

        selected = student_table.selection()

        if not selected:

            messagebox.showwarning(
                "Selection Required",
                "Please select a student from the table.",
                parent=student_window
            )
            return

        values = student_table.item(selected[0], "values")
        student_id = values[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete student {student_id}?",
            parent=student_window
        )

        if confirm:

            students = load_students()

            if student_id in students:

                del students[student_id]
                if not save_students(students):
                    return
                display_students()

                messagebox.showinfo(
                    "Deleted",
                    "Student deleted successfully.",
                    parent=student_window
                )

    # Buttons Frame
    button_frame = tk.Frame(student_window, bg=BG)
    button_frame.pack(pady=15)

    # Add Button
    add_btn = tk.Button(
        button_frame,
        text="Add Student",
        command=add_student,
        bg=NAVY,
        fg=GOLD,
        activebackground=GOLD,
        activeforeground=NAVY,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    add_btn.grid(row=0, column=0, padx=7)
    button_effect(add_btn, NAVY, DARK_NAVY)

    # Display Button
    display_btn = tk.Button(
        button_frame,
        text="Display All",
        command=display_students,
        bg=NAVY,
        fg=WHITE,
        activebackground=GOLD,
        activeforeground=NAVY,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    display_btn.grid(row=0, column=1, padx=7)
    button_effect(display_btn, NAVY, DARK_NAVY)

    # Search Button
    search_btn = tk.Button(
        button_frame,
        text="Search Student",
        command=search_student,
        bg=NAVY,
        fg=WHITE,
        activebackground=GOLD,
        activeforeground=NAVY,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    search_btn.grid(row=0, column=2, padx=7)
    button_effect(search_btn, NAVY, DARK_NAVY)

    # Delete Button
    delete_btn = tk.Button(
        button_frame,
        text="Delete Student",
        command=delete_student,
        bg="#8B2635",
        fg=WHITE,
        activebackground="#B83245",
        activeforeground=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    delete_btn.grid(row=0, column=3, padx=7)
    button_effect(delete_btn, "#8B2635", "#B83245")

    # Load existing records
    display_students()

# ==========================================
# COURSE MANAGEMENT FUNCTION
# ==========================================

def open_course_management():

    course_window = tk.Toplevel(root)
    course_window.title("Course Management")
    course_window.geometry("950x680")
    course_window.configure(bg=BG)
    course_window.resizable(True, True)

    # Load existing data
    def load_data():

        try:
            return read_project_data()

        except (FileNotFoundError, json.JSONDecodeError, OSError) as error:

            messagebox.showerror(
                "File Error",
                f"Could not load data.json.\n\n{error}",
                parent=course_window
            )

            return None

    # Load courses
    def load_courses():

        data = load_data()

        if data is None:
            return None

        return data.get("courses", {})

    # Save courses without disturbing students
    def save_courses(courses):

     data = load_data()

     if data is None:
        return False

     data["courses"] = courses

     try:
        file_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "data.json"
        )

        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

        return True

     except (OSError, json.JSONDecodeError) as error:

        messagebox.showerror(
            "File Error",
            f"Could not save courses.\n{error}",
            parent=course_window
        )

        return False

    # Heading
    tk.Label(
        course_window,
        text="COURSE MANAGEMENT",
        font=("Segoe UI", 23, "bold"),
        bg=NAVY,
        fg=GOLD,
        pady=20
    ).pack(fill="x")

    tk.Label(
        course_window,
        text="Add, search, view and manage academic courses",
        font=("Segoe UI", 11),
        bg=BG,
        fg=MUTED
    ).pack(pady=10)

    # Input Frame
    input_frame = tk.Frame(course_window, bg=BG)
    input_frame.pack(pady=15)

    # Course Code
    tk.Label(
        input_frame,
        text="Course Code",
        font=("Segoe UI", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).grid(row=0, column=0, padx=10, pady=8, sticky="w")

    code_entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 11),
        width=28,
        relief="solid",
        bd=1
    )
    code_entry.grid(row=0, column=1, padx=10, pady=8)

    # Course Title
    tk.Label(
        input_frame,
        text="Course Title",
        font=("Segoe UI", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).grid(row=1, column=0, padx=10, pady=8, sticky="w")

    title_entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 11),
        width=28,
        relief="solid",
        bd=1
    )
    title_entry.grid(row=1, column=1, padx=10, pady=8)

    # Credit Hours
    tk.Label(
        input_frame,
        text="Credit Hours",
        font=("Segoe UI", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).grid(row=2, column=0, padx=10, pady=8, sticky="w")

    credit_entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 11),
        width=28,
        relief="solid",
        bd=1
    )
    credit_entry.grid(row=2, column=1, padx=10, pady=8)

    # Course Table
    table_frame = tk.Frame(course_window, bg=BG)
    table_frame.pack(fill="both", expand=True, padx=25, pady=15)

    columns = ("Code", "Title", "Credit Hours")

    course_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=12
    )

    course_table.heading("Code", text="Course Code")
    course_table.heading("Title", text="Course Title")
    course_table.heading("Credit Hours", text="Credit Hours")

    course_table.column("Code", width=150, anchor="center")
    course_table.column("Title", width=350, anchor="center")
    course_table.column("Credit Hours", width=150, anchor="center")

    course_table.pack(fill="both", expand=True)

    # Display Courses
    def display_courses():

        for item in course_table.get_children():
            course_table.delete(item)

        courses = load_courses()

        if courses is None:
            return

        for code, details in courses.items():

            course_table.insert(
                "",
                "end",
                values=(
                    code,
                    details.get("title", ""),
                    details.get("credit_hours", "")
                )
            )

    # Add Course
    def add_course():

        code = code_entry.get().strip().upper()
        title = title_entry.get().strip()
        credit_hours = credit_entry.get().strip()

        if not code or not title or not credit_hours:

            messagebox.showwarning(
                "Missing Information",
                "Please fill all fields.",
                parent=course_window
            )
            return

        try:
            credit_hours = int(credit_hours)

            if credit_hours <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Credit Hours",
                "Credit hours must be a positive whole number.",
                parent=course_window
            )
            return

        courses = load_courses()

        if courses is None:
            return

        if code in courses:

            messagebox.showerror(
                "Duplicate Course",
                "This Course Code already exists.",
                parent=course_window
            )
            return

        courses[code] = {
            "title": title,
            "credit_hours": credit_hours
        }

        if not save_courses(courses):
            return

        code_entry.delete(0, tk.END)
        title_entry.delete(0, tk.END)
        credit_entry.delete(0, tk.END)

        display_courses()

        messagebox.showinfo(
            "Success",
            "Course added successfully!",
            parent=course_window
        )

    # Search Course
    def search_course():

        code = code_entry.get().strip().upper()

        if not code:

            messagebox.showwarning(
                "Search",
                "Please enter Course Code.",
                parent=course_window
            )
            return

        courses = load_courses()

        if courses is None:
            return

        for item in course_table.get_children():
            course_table.delete(item)

        if code in courses:

            details = courses[code]

            course_table.insert(
                "",
                "end",
                values=(
                    code,
                    details.get("title", ""),
                    details.get("credit_hours", "")
                )
            )

        else:

            messagebox.showinfo(
                "Not Found",
                "Course not found.",
                parent=course_window
            )

    # Delete Course
    def delete_course():

        selected = course_table.selection()

        if not selected:

            messagebox.showwarning(
                "Selection Required",
                "Please select a course from the table.",
                parent=course_window
            )
            return

        values = course_table.item(selected[0], "values")
        code = values[0]

        data = load_data()

        if data is None:
            return

        # Check whether course is registered
        for student in data.get("students", {}).values():

            registrations = student.get("registrations", {})

            for semester_courses in registrations.values():

                if code in semester_courses:

                    messagebox.showerror(
                        "Course In Use",
                        "This course is registered by a student "
                        "and cannot be deleted.",
                        parent=course_window
                    )
                    return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete course {code}?",
            parent=course_window
        )

        if confirm:

            courses = data.get("courses", {})

            if code in courses:

                del courses[code]

                if not save_courses(courses):
                    return

                display_courses()

                messagebox.showinfo(
                    "Deleted",
                    "Course deleted successfully.",
                    parent=course_window
                )

    # Buttons Frame
    button_frame = tk.Frame(course_window, bg=BG)
    button_frame.pack(pady=15)

    # Add Button
    add_btn = tk.Button(
        button_frame,
        text="Add Course",
        command=add_course,
        bg=NAVY,
        fg=GOLD,
        activebackground=GOLD,
        activeforeground=NAVY,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    add_btn.grid(row=0, column=0, padx=7)
    button_effect(add_btn, NAVY, DARK_NAVY)

    # Display Button
    display_btn = tk.Button(
        button_frame,
        text="Display All",
        command=display_courses,
        bg=NAVY,
        fg=WHITE,
        activebackground=GOLD,
        activeforeground=NAVY,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    display_btn.grid(row=0, column=1, padx=7)
    button_effect(display_btn, NAVY, DARK_NAVY)

    # Search Button
    search_btn = tk.Button(
        button_frame,
        text="Search Course",
        command=search_course,
        bg=NAVY,
        fg=WHITE,
        activebackground=GOLD,
        activeforeground=NAVY,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    search_btn.grid(row=0, column=2, padx=7)
    button_effect(search_btn, NAVY, DARK_NAVY)

    # Delete Button
    delete_btn = tk.Button(
        button_frame,
        text="Delete Course",
        command=delete_course,
        bg="#8B2635",
        fg=WHITE,
        activebackground="#B83245",
        activeforeground=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    delete_btn.grid(row=0, column=3, padx=7)
    button_effect(delete_btn, "#8B2635", "#B83245")

    # Load Existing Courses
    display_courses()
# ==========================================
# REGISTRATION & MARKS FUNCTION
# ==========================================

def open_registration_management():

    registration_window = tk.Toplevel(root)
    registration_window.title("Registration & Marks")
    registration_window.geometry("1050x720")
    registration_window.configure(bg=BG)
    registration_window.resizable(True, True)

    # Load complete data
    # Load complete data
    def load_data():

        try:
            return read_project_data()

        except (FileNotFoundError, json.JSONDecodeError, OSError) as error:

            messagebox.showerror(
                "File Error",
                f"Could not load data.json.\n\n{error}",
                parent=registration_window
            )

            return None

    # Save complete data without losing existing records
    # Save complete data without losing existing records
    def save_data(data):

     try:
        file_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "data.json"
        )

        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

     except OSError as error:
        messagebox.showerror(
            "File Error",
            f"Could not save data.json.\n\n{error}",
            parent=registration_window
        )
        return False

     return True
    # Heading
    tk.Label(
        registration_window,
        text="REGISTRATION & MARKS",
        font=("Segoe UI", 23, "bold"),
        bg=NAVY,
        fg=GOLD,
        pady=20
    ).pack(fill="x")

    tk.Label(
        registration_window,
        text="Register students in courses and manage their marks",
        font=("Segoe UI", 11),
        bg=BG,
        fg=MUTED
    ).pack(pady=10)

    # Input Frame
    input_frame = tk.Frame(registration_window, bg=BG)
    input_frame.pack(pady=15)

    # Student ID
    tk.Label(
        input_frame,
        text="Student ID",
        font=("Segoe UI", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).grid(row=0, column=0, padx=12, pady=10, sticky="w")

    student_combo = ttk.Combobox(
        input_frame,
        font=("Segoe UI", 11),
        width=25,
        state="readonly"
    )
    student_combo.grid(row=0, column=1, padx=12, pady=10)

    # Course Code
    tk.Label(
        input_frame,
        text="Course Code",
        font=("Segoe UI", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).grid(row=0, column=2, padx=12, pady=10, sticky="w")

    course_combo = ttk.Combobox(
        input_frame,
        font=("Segoe UI", 11),
        width=25,
        state="readonly"
    )
    course_combo.grid(row=0, column=3, padx=12, pady=10)

    # Semester
    tk.Label(
        input_frame,
        text="Semester",
        font=("Segoe UI", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).grid(row=1, column=0, padx=12, pady=10, sticky="w")

    semester_entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 11),
        width=28,
        relief="solid",
        bd=1
    )
    semester_entry.grid(row=1, column=1, padx=12, pady=10)

    # Marks
    tk.Label(
        input_frame,
        text="Marks (0-100)",
        font=("Segoe UI", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).grid(row=1, column=2, padx=12, pady=10, sticky="w")

    marks_entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 11),
        width=28,
        relief="solid",
        bd=1
    )
    marks_entry.grid(row=1, column=3, padx=12, pady=10)

    # Refresh Student and Course Lists
    def refresh_dropdowns():

        data = load_data()

        if data is None:
            return

        student_combo["values"] = tuple(
            data.get("students", {}).keys()
        )

        course_combo["values"] = tuple(
            data.get("courses", {}).keys()
        )

    # Table Frame
    table_frame = tk.Frame(registration_window, bg=BG)
    table_frame.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=15
    )

    columns = (
        "Student ID",
        "Semester",
        "Course Code",
        "Marks"
    )

    registration_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=12
    )

    registration_table.heading(
        "Student ID",
        text="Student ID"
    )

    registration_table.heading(
        "Semester",
        text="Semester"
    )

    registration_table.heading(
        "Course Code",
        text="Course Code"
    )

    registration_table.heading(
        "Marks",
        text="Marks"
    )

    registration_table.column(
        "Student ID",
        width=140,
        anchor="center"
    )

    registration_table.column(
        "Semester",
        width=220,
        anchor="center"
    )

    registration_table.column(
        "Course Code",
        width=180,
        anchor="center"
    )

    registration_table.column(
        "Marks",
        width=120,
        anchor="center"
    )

    registration_table.pack(fill="both", expand=True)

    # Display All Registrations
    def display_registrations():

        for item in registration_table.get_children():
            registration_table.delete(item)

        data = load_data()

        if data is None:
            return

        students = data.get("students", {})

        for student_id, details in students.items():

            registrations = details.get("registrations", {})

            for semester, courses in registrations.items():

                for course_code, marks_details in courses.items():

                    registration_table.insert(
                        "",
                        "end",
                        values=(
                            student_id,
                            semester,
                            course_code,
                            marks_details.get("marks", "")
                        )
                    )

    # Register Course
    def register_course():

        student_id = student_combo.get()
        course_code = course_combo.get()
        semester = semester_entry.get().strip()
        marks_text = marks_entry.get().strip()

        if not student_id or not course_code or not semester or not marks_text:

            messagebox.showwarning(
                "Missing Information",
                "Please fill all fields.",
                parent=registration_window
            )
            return

        try:
            marks = float(marks_text)

            if not 0 <= marks <= 100:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Marks",
                "Marks must be a number between 0 and 100.",
                parent=registration_window
            )
            return

        data = load_data()

        if data is None:
            return

        students = data.get("students", {})
        courses = data.get("courses", {})

        if student_id not in students:

            messagebox.showerror(
                "Student Not Found",
                "Selected student does not exist.",
                parent=registration_window
            )
            return

        if course_code not in courses:

            messagebox.showerror(
                "Course Not Found",
                "Selected course does not exist.",
                parent=registration_window
            )
            return

        student = students[student_id]

        registrations = student.setdefault("registrations", {})

        semester_courses = registrations.setdefault(semester, {})

        if course_code in semester_courses:

            messagebox.showerror(
                "Duplicate Registration",
                "This student is already registered in this course "
                "for this semester.",
                parent=registration_window
            )
            return

        semester_courses[course_code] = {
            "marks": marks
        }

        if not save_data(data):
            return

        display_registrations()

        marks_entry.delete(0, tk.END)

        messagebox.showinfo(
            "Success",
            "Course registered successfully!",
            parent=registration_window
        )

    # Update Existing Marks
    def update_marks():

        selected = registration_table.selection()

        if not selected:

            messagebox.showwarning(
                "Selection Required",
                "Please select a registration from the table.",
                parent=registration_window
            )
            return

        marks_text = marks_entry.get().strip()

        if not marks_text:

            messagebox.showwarning(
                "Missing Marks",
                "Please enter the updated marks.",
                parent=registration_window
            )
            return

        try:
            marks = float(marks_text)

            if not 0 <= marks <= 100:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Marks",
                "Marks must be a number between 0 and 100.",
                parent=registration_window
            )
            return

        values = registration_table.item(
            selected[0],
            "values"
        )

        student_id = values[0]
        semester = values[1]
        course_code = values[2]

        data = load_data()

        if data is None:
            return

        students = data.get("students", {})

        if student_id not in students:
            return

        registrations = students[student_id].get(
            "registrations", {}
        )

        if semester not in registrations:
            return

        if course_code not in registrations[semester]:
            return

        registrations[semester][course_code]["marks"] = marks

        if not save_data(data):
            return

        display_registrations()

        marks_entry.delete(0, tk.END)

        messagebox.showinfo(
            "Success",
            "Marks updated successfully!",
            parent=registration_window
        )

    # Select Registration from Table
    def select_registration(event):

        selected = registration_table.selection()

        if not selected:
            return

        values = registration_table.item(
            selected[0],
            "values"
        )

        student_combo.set(values[0])
        semester_entry.delete(0, tk.END)
        semester_entry.insert(0, values[1])

        course_combo.set(values[2])

        marks_entry.delete(0, tk.END)
        marks_entry.insert(0, values[3])

    registration_table.bind(
        "<<TreeviewSelect>>",
        select_registration
    )

    # Buttons Frame
    button_frame = tk.Frame(registration_window, bg=BG)
    button_frame.pack(pady=15)

    # Register Button
    register_btn = tk.Button(
        button_frame,
        text="Register Course",
        command=register_course,
        bg=NAVY,
        fg=GOLD,
        activebackground=GOLD,
        activeforeground=NAVY,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    register_btn.grid(row=0, column=0, padx=8)
    button_effect(register_btn, NAVY, DARK_NAVY)

    # Update Marks Button
    update_btn = tk.Button(
        button_frame,
        text="Update Marks",
        command=update_marks,
        bg=NAVY,
        fg=WHITE,
        activebackground=GOLD,
        activeforeground=NAVY,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    update_btn.grid(row=0, column=1, padx=8)
    button_effect(update_btn, NAVY, DARK_NAVY)

    # Display Button
    display_btn = tk.Button(
        button_frame,
        text="Display All",
        command=display_registrations,
        bg=NAVY,
        fg=WHITE,
        activebackground=GOLD,
        activeforeground=NAVY,
        font=("Segoe UI", 10, "bold"),
        relief="raised",
        bd=2,
        padx=15,
        pady=9,
        cursor="hand2"
    )
    display_btn.grid(row=0, column=2, padx=8)
    button_effect(display_btn, NAVY, DARK_NAVY)

    # Load Existing Data
    refresh_dropdowns()
    display_registrations()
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
def open_transcript_management():

    window = tk.Toplevel(root)
    window.title("Academic Transcript")
    window.geometry("1050x720")
    window.configure(bg=BG)

    tk.Label(
        window,
        text="ACADEMIC TRANSCRIPT",
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=NAVY
    ).pack(pady=20)

    # Student Selection
    selection_frame = tk.Frame(window, bg=BG)
    selection_frame.pack(pady=10)

    tk.Label(
        selection_frame,
        text="Select Student ID:",
        font=("Arial", 12, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(side="left", padx=10)

    student_id_var = tk.StringVar()

    student_dropdown = ttk.Combobox(
        selection_frame,
        textvariable=student_id_var,
        state="readonly",
        width=25
    )
    student_dropdown.pack(side="left", padx=10)

    # Generate Button Area
    button_frame = tk.Frame(window, bg=BG)
    button_frame.pack(side="bottom", fill="x", pady=10)

    # Transcript Display
    transcript_frame = tk.Frame(window, bg=WHITE)
    transcript_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    transcript_text = tk.Text(
        transcript_frame,
        font=("Consolas", 11),
        bg=WHITE,
        fg=TEXT,
        wrap="word",
        relief="flat"
    )
    transcript_text.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )
    def generate_transcript():

        student_id = student_id_var.get()

        if not student_id:
            messagebox.showwarning(
                "Selection Required",
                "Please select a Student ID."
            )
            return

        data = read_project_data()

        students = data.get("students", {})
        courses = data.get("courses", {})

        if student_id not in students:
            messagebox.showerror(
                "Error",
                "Student not found!"
            )
            return

        student = students[student_id]
        registrations = student.get("registrations", {})

        transcript_text.delete("1.0", tk.END)

        transcript_text.insert(
            tk.END,
            "STUDENT ACADEMIC TRANSCRIPT\n"
        )
        transcript_text.insert(
            tk.END,
            "=" * 65 + "\n\n"
        )

        transcript_text.insert(
            tk.END,
            f"Student ID: {student_id}\n"
        )
        transcript_text.insert(
            tk.END,
            f"Name: {student['name']}\n"
        )
        transcript_text.insert(
            tk.END,
            f"Department: {student['department']}\n"
        )

        transcript_text.insert(
            tk.END,
            "\n" + "=" * 65 + "\n"
        )

        if not registrations:
            transcript_text.insert(
                tk.END,
                "\nNo course registrations found."
            )
            return

        total_quality_points = 0
        total_credit_hours = 0

        for semester, semester_courses in registrations.items():

            transcript_text.insert(
                tk.END,
                f"\nSEMESTER: {semester}\n"
            )
            transcript_text.insert(
                tk.END,
                "-" * 65 + "\n"
            )

            semester_quality_points = 0
            semester_credit_hours = 0

            for course_code, details in semester_courses.items():

                if course_code not in courses:
                    continue

                marks = details["marks"]
                grade, grade_point = calculate_grade(marks)

                credit_hours = courses[course_code]["credit_hours"]
                course_title = courses[course_code]["title"]

                quality_points = grade_point * credit_hours

                semester_quality_points += quality_points
                semester_credit_hours += credit_hours

                total_quality_points += quality_points
                total_credit_hours += credit_hours

                transcript_text.insert(
                    tk.END,
                    f"\nCourse Code: {course_code}\n"
                    f"Course Title: {course_title}\n"
                    f"Credit Hours: {credit_hours}\n"
                    f"Marks: {marks}\n"
                    f"Grade: {grade}\n"
                    f"Grade Point: {grade_point}\n"
                )

            if semester_credit_hours > 0:

                semester_gpa = (
                    semester_quality_points / semester_credit_hours
                )

                transcript_text.insert(
                    tk.END,
                    f"\nSemester GPA: {semester_gpa:.2f}\n"
                )

            transcript_text.insert(
                tk.END,
                "\n" + "-" * 65 + "\n"
            )

        if total_credit_hours > 0:

            cgpa = total_quality_points / total_credit_hours

            transcript_text.insert(
                tk.END,
                f"\nOVERALL CGPA: {cgpa:.2f}\n"
            )

        else:
            transcript_text.insert(
                tk.END,
                "\nCGPA: Not Available"
            )

    # Generate Button
    generate_button = tk.Button(
        button_frame,
        text="Generate Transcript",
        font=("Arial", 12, "bold"),
        bg=GOLD,
        fg=NAVY,
        activebackground=NAVY,
        activeforeground=WHITE,
        relief="raised",
        bd=3,
        cursor="hand2",
        width=25,
        height=2,
        padx=10,
        pady=5,
        command=generate_transcript
    )
    generate_button.pack(
        pady=8,
        ipadx=5,
        ipady=3
    )

    button_effect(generate_button, GOLD, "#E5C45B")

    # Load Student IDs
    data = read_project_data()
    students = data.get("students", {})

    student_dropdown["values"] = list(students.keys())  
def open_gpa_cgpa_management():

    window = tk.Toplevel(root)
    window.title("GPA & CGPA Management")
    window.geometry("950x650")
    window.configure(bg=BG)

    tk.Label(
        window,
        text="GPA & CGPA MANAGEMENT",
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=NAVY
    ).pack(pady=20)

    selection_frame = tk.Frame(window, bg=BG)
    selection_frame.pack(pady=15)

    tk.Label(
        selection_frame,
        text="Select Student ID:",
        font=("Arial", 12, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(side="left", padx=10)

    student_id_var = tk.StringVar()

    student_dropdown = ttk.Combobox(
        selection_frame,
        textvariable=student_id_var,
        state="readonly",
        width=25
    )
    student_dropdown.pack(side="left", padx=10)
    # Button Area
    button_frame = tk.Frame(window, bg=BG)
    button_frame.pack(side="bottom", fill="x", pady=10)
    result_frame = tk.Frame(window, bg=WHITE)
    result_frame.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=15
    )

    result_text = tk.Text(
        result_frame,
        font=("Consolas", 12),
        bg=WHITE,
        fg=TEXT,
        wrap="word",
        relief="flat"
    )
    result_text.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=15
    )

    def calculate_results():

        student_id = student_id_var.get()

        if not student_id:
            messagebox.showwarning(
                "Selection Required",
                "Please select a Student ID."
            )
            return

        data = read_project_data()

        students = data.get("students", {})
        courses = data.get("courses", {})

        student = students.get(student_id)

        if student is None:
            messagebox.showerror(
                "Error",
                "Student not found!"
            )
            return

        registrations = student.get("registrations", {})

        result_text.delete("1.0", tk.END)

        result_text.insert(
            tk.END,
            "STUDENT GPA & CGPA REPORT\n"
        )
        result_text.insert(
            tk.END,
            "=" * 55 + "\n\n"
        )

        result_text.insert(
            tk.END,
            f"Student ID: {student_id}\n"
        )
        result_text.insert(
            tk.END,
            f"Name: {student['name']}\n"
        )
        result_text.insert(
            tk.END,
            f"Department: {student['department']}\n\n"
        )

        total_quality_points = 0
        total_credit_hours = 0

        for semester, semester_courses in registrations.items():

            semester_quality_points = 0
            semester_credit_hours = 0

            for course_code, details in semester_courses.items():

                if course_code not in courses:
                    continue

                marks = details["marks"]
                grade, grade_point = calculate_grade(marks)

                credit_hours = courses[course_code]["credit_hours"]

                semester_quality_points += grade_point * credit_hours
                semester_credit_hours += credit_hours

            total_quality_points += semester_quality_points
            total_credit_hours += semester_credit_hours

            if semester_credit_hours > 0:

                gpa = (
                    semester_quality_points / semester_credit_hours
                )

                result_text.insert(
                    tk.END,
                    f"{semester}\n"
                    f"Credit Hours: {semester_credit_hours}\n"
                    f"Quality Points: {semester_quality_points:.2f}\n"
                    f"GPA: {gpa:.2f}\n"
                )

                result_text.insert(
                    tk.END,
                    "-" * 55 + "\n"
                )

        if total_credit_hours > 0:

            cgpa = total_quality_points / total_credit_hours

            result_text.insert(
                tk.END,
                f"\nTotal Credit Hours: {total_credit_hours}\n"
                f"Total Quality Points: {total_quality_points:.2f}\n"
                f"Overall CGPA: {cgpa:.2f}\n"
            )

        else:
            result_text.insert(
                tk.END,
                "\nNo course registrations found."
            )

    calculate_button = tk.Button(
        button_frame,
        text="CALCULATE GPA & CGPA",
        font=("Arial", 12, "bold"),
        bg=GOLD,
        fg=NAVY,
        relief="raised",
        bd=3,
        cursor="hand2",
        padx=25,
        pady=10,
        command=calculate_results
    )

    calculate_button.pack(pady=8,ipadx=5,ipady=3)

    button_effect(calculate_button, GOLD, "#E5C45B")

    data = read_project_data()
    students = data.get("students", {})

    student_dropdown["values"] = list(students.keys())      
# ==========================================
# DASHBOARD MENU
# ==========================================

menu_items = [
    "Home",
    "Student Management",
    "Course Management",
    "Registration & Marks",
    "Academic Transcript",
    "GPA & CGPA"
]

for item in menu_items:

    if item == "Student Management":

        student_menu_button = tk.Button(
            sidebar,
            text="  " + item,
            font=("Segoe UI", 12, "bold"),
            bg=DARK_NAVY,
            fg=WHITE,
            activebackground=GOLD,
            activeforeground=NAVY,
            relief="raised",
            bd=2,
            anchor="w",
            padx=15,
            pady=15,
            cursor="hand2",
            command=open_student_management
        )

        student_menu_button.pack(
            fill="x",
            padx=12,
            pady=4
        )

        button_effect(
            student_menu_button,
            DARK_NAVY,
            NAVY
        )
    elif item == "Course Management":

        course_menu_button = tk.Button(
            sidebar,
            text="  " + item,
            font=("Segoe UI", 12, "bold"),
            bg=DARK_NAVY,
            fg=WHITE,
            activebackground=GOLD,
            activeforeground=NAVY,
            relief="raised",
            bd=2,
            anchor="w",
            padx=15,
            pady=15,
            cursor="hand2",
            command=open_course_management
        )

        course_menu_button.pack(
            fill="x",
            padx=12,
            pady=4
        )

        button_effect(
            course_menu_button,
            DARK_NAVY,
            NAVY
        )
    elif item == "Registration & Marks":

        registration_menu_button = tk.Button(
            sidebar,
            text="  " + item,
            font=("Segoe UI", 12, "bold"),
            bg=DARK_NAVY,
            fg=WHITE,
            activebackground=GOLD,
            activeforeground=NAVY,
            relief="raised",
            bd=2,
            anchor="w",
            padx=15,
            pady=15,
            cursor="hand2",
            command=open_registration_management
        )

        registration_menu_button.pack(
            fill="x",
            padx=12,
            pady=4
        )

        button_effect(
            registration_menu_button,
            DARK_NAVY,
            NAVY
        ) 
    elif item == "Academic Transcript":

        btn = tk.Button(
           sidebar,
           text="Academic Transcript",
           font=("Arial", 11),
           bg=NAVY,
           fg=WHITE,
           activebackground=GOLD,
           activeforeground=NAVY,
           relief="raised",
           bd=2,
           anchor="w",
           padx=15,
           pady=12,
           command=open_transcript_management
        )

        btn.pack(fill="x", padx=15, pady=5)

        button_effect(btn, NAVY, DARK_NAVY) 
    elif item == "GPA & CGPA":

            btn = tk.Button(
                sidebar,
                text="GPA & CGPA",
                font=("Arial", 11),
                bg=NAVY,
                fg=WHITE,
                activebackground=GOLD,
                activeforeground=NAVY,
                relief="raised",
                bd=2,
                anchor="w",
                padx=15,
                pady=12,
                command=open_gpa_cgpa_management
            )

            btn.pack(fill="x", padx=15, pady=5)

            button_effect(btn, NAVY, DARK_NAVY)         
    else:

        tk.Label(
            sidebar,
            text="  " + item,
            font=("Segoe UI", 12, "bold"),
            bg=DARK_NAVY,
            fg=WHITE,
            anchor="w",
            padx=15,
            pady=15
        ).pack(fill="x", padx=12, pady=4)


# ==========================================
# DASHBOARD CONTENT
# ==========================================

content = tk.Frame(main_frame, bg=BG)
content.pack(
    side="left",
    fill="both",
    expand=True,
    padx=35,
    pady=30
)

tk.Label(
    content,
    text="Welcome Back!",
    font=("Segoe UI", 27, "bold"),
    bg=BG,
    fg=NAVY
).pack(anchor="w")

tk.Label(
    content,
    text="Student Academic Management System",
    font=("Segoe UI", 12),
    bg=BG,
    fg=MUTED
).pack(anchor="w", pady=(5, 25))


# Gold Divider
tk.Frame(
    content,
    bg=GOLD,
    height=3
).pack(fill="x", pady=(0, 25))


tk.Label(
    content,
    text="SYSTEM OVERVIEW",
    font=("Segoe UI", 15, "bold"),
    bg=BG,
    fg=NAVY
).pack(anchor="w", pady=(0, 15))


# ==========================================
# DASHBOARD CARDS
# ==========================================

card_frame = tk.Frame(content, bg=BG)
card_frame.pack(fill="both", expand=True)

cards = [
    ("01", "STUDENTS", "Manage student information"),
    ("02", "COURSES", "Manage academic courses"),
    ("03", "REGISTRATION", "Manage course registrations"),
    ("04", "TRANSCRIPTS", "View academic performance")
]

for i, (number, title, description) in enumerate(cards):

    card = tk.Frame(
        card_frame,
        bg=WHITE,
        highlightbackground="#E1E5EC",
        highlightthickness=1
    )

    card.grid(
        row=i // 2,
        column=i % 2,
        padx=12,
        pady=12,
        sticky="nsew"
    )

    tk.Label(
        card,
        text=number,
        font=("Segoe UI", 13, "bold"),
        bg=WHITE,
        fg=GOLD
    ).pack(anchor="w", padx=22, pady=(20, 5))

    tk.Label(
        card,
        text=title,
        font=("Segoe UI", 17, "bold"),
        bg=WHITE,
        fg=NAVY
    ).pack(anchor="w", padx=22, pady=5)

    tk.Label(
        card,
        text=description,
        font=("Segoe UI", 10),
        bg=WHITE,
        fg=MUTED,
        wraplength=280,
        justify="left",
        anchor="w"
    ).pack(anchor="w", padx=22, pady=(3, 20))


card_frame.grid_columnconfigure(0, weight=1)
card_frame.grid_columnconfigure(1, weight=1)
card_frame.grid_rowconfigure(0, weight=1)
card_frame.grid_rowconfigure(1, weight=1)


# ==========================================
# FOOTER
# ==========================================

footer = tk.Frame(root, bg=NAVY, height=42)
footer.pack(side="bottom", fill="x")
footer.pack_propagate(False)

tk.Label(
    footer,
    text="Developed by Amina Kiani  |  BS Artificial Intelligence",
    font=("Segoe UI", 10, "bold"),
    bg=NAVY,
    fg=GOLD
).pack(pady=10)


# ==========================================
# RUN APPLICATION
# ==========================================

root.mainloop()


    
