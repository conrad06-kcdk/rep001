
# Student Registration System using Tkinter
# This program allows adding, removing, updating students
# and displaying the total number of registered students.

import tkinter as tk
from tkinter import ttk, messagebox

# Dictionary to store student data
# Format: {reg_no: {"name": name, "course": course}}
students = {}

# ---------------- ADD STUDENT FUNCTION ----------------
def add_student():
    reg = reg_entry.get()
    name = name_entry.get()
    course = course_entry.get()

    # Check if fields are empty
    if reg == "" or name == "" or course == "":
        messagebox.showwarning("Input Error", "Please fill all fields")
        return

    # Add student to dictionary
    students[reg] = {"name": name, "course": course}
    messagebox.showinfo("Success", "Student added successfully")

    update_list()
    clear_fields()

# ---------------- REMOVE STUDENT FUNCTION ----------------
def remove_student():
    reg = reg_entry.get()

    if reg in students:
        del students[reg]
        messagebox.showinfo("Success", "Student removed")
        update_list()
        clear_fields()
    else:
        messagebox.showerror("Error", "Student not found")

# ---------------- UPDATE STUDENT FUNCTION ----------------
def update_student():
    reg = reg_entry.get()

    if reg in students:
        students[reg]["name"] = name_entry.get()
        students[reg]["course"] = course_entry.get()

        messagebox.showinfo("Success", "Student updated")
        update_list()
        clear_fields()
    else:
        messagebox.showerror("Error", "Student not found")

# ---------------- TOTAL STUDENTS FUNCTION ----------------
def total_students():
    total = len(students)
    messagebox.showinfo("Total Students", f"Total students: {total}")

# ---------------- UPDATE LIST DISPLAY ----------------
def update_list():
    student_list.delete(*student_list.get_children())

    for reg, data in students.items():
        student_list.insert("", "end", values=(reg, data["name"], data["course"]))

# ---------------- CLEAR INPUT FIELDS ----------------
def clear_fields():
    reg_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)

# ---------------- GUI WINDOW ----------------
root = tk.Tk()
root.title("Student Registration System")
root.geometry("600x400")

# Title Label
title = tk.Label(root, text="Student Registration System", font=("Arial", 16, "bold"))
title.pack(pady=10)

# ---------------- INPUT FRAME ----------------
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

# Registration number
tk.Label(input_frame, text="Reg No").grid(row=0, column=0, padx=5, pady=5)
reg_entry = tk.Entry(input_frame)
reg_entry.grid(row=0, column=1, padx=5)

# Student name
tk.Label(input_frame, text="Name").grid(row=1, column=0, padx=5, pady=5)
name_entry = tk.Entry(input_frame)
name_entry.grid(row=1, column=1, padx=5)

# Course
tk.Label(input_frame, text="Course").grid(row=2, column=0, padx=5, pady=5)
course_entry = tk.Entry(input_frame)
course_entry.grid(row=2, column=1, padx=5)

# ---------------- BUTTONS FRAME ----------------
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_btn = tk.Button(button_frame, text="Add Student", command=add_student, width=15)
add_btn.grid(row=0, column=0, padx=5)

remove_btn = tk.Button(button_frame, text="Remove Student", command=remove_student, width=15)
remove_btn.grid(row=0, column=1, padx=5)

update_btn = tk.Button(button_frame, text="Update Student", command=update_student, width=15)
update_btn.grid(row=0, column=2, padx=5)

total_btn = tk.Button(button_frame, text="Total Students", command=total_students, width=15)
total_btn.grid(row=0, column=3, padx=5)

# ---------------- STUDENT LIST TABLE ----------------
columns = ("Reg No", "Name", "Course")

student_list = ttk.Treeview(root, columns=columns, show="headings")
student_list.heading("Reg No", text="Reg No")
student_list.heading("Name", text="Name")
student_list.heading("Course", text="Course")

student_list.pack(fill="both", expand=True, pady=10)

# Run the application
root.mainloop()