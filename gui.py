
import customtkinter as ctk
from tkinter import ttk, messagebox
from database import connect_db

# Appearance
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("Student Management System")
root.geometry("1150x720")
root.minsize(1000, 650)
root.configure(fg_color="#F3F6FC")

# Colors
NAVY = "#14213D"
BLUE = "#2563EB"
BG = "#F3F6FC"
WHITE = "#FFFFFF"
TEXT = "#172B4D"
MUTED = "#64748B"

# Sidebar
sidebar = ctk.CTkFrame(root, width=220, fg_color=NAVY, corner_radius=0)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

ctk.CTkLabel(
    sidebar,
    text="🎓  STUDENT\n      PORTAL",
    font=("Arial", 23, "bold"),
    text_color="white",
    justify="left"
).pack(pady=(35, 45), padx=20, anchor="w")

ctk.CTkLabel(
    sidebar,
    text="MAIN MENU",
    font=("Arial", 12, "bold"),
    text_color="#93A4C2"
).pack(anchor="w", padx=22, pady=10)

# Main content
main = ctk.CTkFrame(root, fg_color=BG, corner_radius=0)
main.pack(side="left", fill="both", expand=True, padx=25, pady=20)

ctk.CTkLabel(
    main,
    text="Student Management Dashboard",
    font=("Arial", 27, "bold"),
    text_color=TEXT
).pack(anchor="w", pady=(5, 3))

ctk.CTkLabel(
    main,
    text="Manage student records easily and efficiently.",
    font=("Arial", 13),
    text_color=MUTED
).pack(anchor="w", pady=(0, 20))

# Dashboard card
stats = ctk.CTkFrame(main, fg_color=WHITE, corner_radius=15)
stats.pack(fill="x", pady=8)

ctk.CTkLabel(
    stats,
    text="TOTAL STUDENTS",
    font=("Arial", 12, "bold"),
    text_color=MUTED
).pack(anchor="w", padx=22, pady=(15, 0))

count_label = ctk.CTkLabel(
    stats,
    text="0",
    font=("Arial", 32, "bold"),
    text_color=BLUE
)
count_label.pack(anchor="w", padx=22, pady=(0, 15))

# Registration form
form = ctk.CTkFrame(main, fg_color=WHITE, corner_radius=15)
form.pack(fill="x", pady=12)

ctk.CTkLabel(
    form,
    text="Student Information",
    font=("Arial", 19, "bold"),
    text_color=TEXT
).grid(row=0, column=0, columnspan=4, padx=20, pady=15, sticky="w")

fields = ["Student ID", "Name", "Age", "Department", "Email"]
entries = {}

for i, field in enumerate(fields):
    row = 1 + i // 3
    col = (i % 3) * 2

    ctk.CTkLabel(
        form, text=field,
        font=("Arial", 12, "bold"),
        text_color=MUTED
    ).grid(row=row, column=col, padx=(20, 5), pady=8, sticky="w")

    entry = ctk.CTkEntry(
        form,
        width=180,
        height=36,
        placeholder_text="Enter " + field.lower(),
        corner_radius=8,
        border_color="#DCE3EF"
    )
    entry.grid(row=row, column=col+1, padx=(5, 15), pady=8)

    entries[field] = entry

# Table
table_card = ctk.CTkFrame(main, fg_color=WHITE, corner_radius=15)
table_card.pack(fill="both", expand=True, pady=12)

ctk.CTkLabel(
    table_card,
    text="Student Records",
    font=("Arial", 19, "bold"),
    text_color=TEXT
).pack(anchor="w", padx=20, pady=15)

search_entry = ctk.CTkEntry(
    table_card,
    width=250,
    height=35,
    placeholder_text="Search by student ID..."
)
search_entry.pack(anchor="w", padx=20, pady=(0, 12))

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    background="white",
    foreground=TEXT,
    rowheight=32,
    fieldbackground="white",
    font=("Arial", 10)
)
style.configure(
    "Treeview.Heading",
    background=NAVY,
    foreground="white",
    font=("Arial", 10, "bold"),
    padding=8
)
style.map("Treeview", background=[("selected", "#DBEAFE")],
          foreground=[("selected", NAVY)])

columns = ("ID", "Name", "Age", "Department", "Email")
table = ttk.Treeview(
    table_card,
    columns=columns,
    show="headings",
    height=8
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=130, anchor="center")

table.pack(fill="both", expand=True, padx=20, pady=(0, 18))


def clear_fields():
    for entry in entries.values():
        entry.delete(0, "end")


def get_values():
    student_id = entries["Student ID"].get().strip()
    name = entries["Name"].get().strip()
    age = entries["Age"].get().strip()
    department = entries["Department"].get().strip()
    email = entries["Email"].get().strip()

    if not all([name, age, department, email]):
        messagebox.showwarning("Warning", "Please fill all required fields!")
        return None

    try:
        age = int(age)
        if age <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter a valid positive age!")
        return None

    return student_id, name, age, department, email


def refresh_table():
    for item in table.get_children():
        table.delete(item)

    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    for record in records:
        table.insert("", "end", values=record)

    count_label.configure(text=str(len(records)))

    cursor.close()
    db.close()


def add_student():
    values = get_values()
    if not values:
        return

    _, name, age, department, email = values

    db = connect_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO students(name, age, department, email) VALUES(%s,%s,%s,%s)",
        (name, age, department, email)
    )
    db.commit()
    cursor.close()
    db.close()

    messagebox.showinfo("Success", "Student added successfully!")
    clear_fields()
    refresh_table()


def search_student():
    student_id = search_entry.get().strip()

    if not student_id.isdigit():
        messagebox.showwarning("Warning", "Enter a valid ID!")
        return

    for item in table.get_children():
        table.delete(item)

    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM students WHERE id=%s", (student_id,))
    record = cursor.fetchone()
    cursor.close()
    db.close()

    if record:
        table.insert("", "end", values=record)
    else:
        messagebox.showinfo("Result", "Student not found!")


def update_student():
    values = get_values()
    if not values:
        return

    student_id, name, age, department, email = values

    if not student_id.isdigit():
        messagebox.showwarning("Warning", "Enter a valid student ID!")
        return

    db = connect_db()
    cursor = db.cursor()
    cursor.execute(
        """UPDATE students SET name=%s, age=%s,
        department=%s, email=%s WHERE id=%s""",
        (name, age, department, email, student_id)
    )
    db.commit()
    updated = cursor.rowcount
    cursor.close()
    db.close()

    if updated:
        messagebox.showinfo("Success", "Student updated successfully!")
    else:
        messagebox.showinfo("Result", "Student not found or no changes made.")

    clear_fields()
    refresh_table()


def delete_student():
    student_id = entries["Student ID"].get().strip()

    if not student_id.isdigit():
        messagebox.showwarning("Warning", "Enter a valid Student ID!")
        return

    if not messagebox.askyesno("Confirm", "Delete this student?"):
        return

    db = connect_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM students WHERE id=%s", (student_id,))
    db.commit()
    deleted = cursor.rowcount
    cursor.close()
    db.close()

    if deleted:
        messagebox.showinfo("Success", "Student deleted successfully!")
    else:
        messagebox.showinfo("Result", "Student not found!")

    clear_fields()
    refresh_table()


def select_student(event):
    selected = table.selection()
    if selected:
        values = table.item(selected[0], "values")
        for i, field in enumerate(fields):
            entries[field].delete(0, "end")
            entries[field].insert(0, values[i])


def button(parent, text, command, color=BLUE):
    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        fg_color=color,
        hover_color=NAVY,
        corner_radius=8,
        height=36,
        font=("Arial", 12, "bold")
    )

# Action buttons
actions = ctk.CTkFrame(form, fg_color="transparent")
actions.grid(row=3, column=0, columnspan=6, padx=15, pady=18)

button(actions, "＋ Add", add_student).pack(side="left", padx=5)
button(actions, "↻ View All", refresh_table).pack(side="left", padx=5)
button(actions, "✎ Update", update_student, "#0F766E").pack(side="left", padx=5)
button(actions, "✕ Delete", delete_student, "#DC2626").pack(side="left", padx=5)
button(actions, "Clear", clear_fields, "#64748B").pack(side="left", padx=5)
button(table_card, "Search", search_student).pack(anchor="w", padx=20, pady=(0, 12))

table.bind("<<TreeviewSelect>>", select_student)

# Initial load
try:
    refresh_table()
except Exception as error:
    messagebox.showerror("Database Error", str(error))

root.mainloop()
