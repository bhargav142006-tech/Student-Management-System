🎓 Student Management System

A desktop-based Student Management System developed using Python, CustomTkinter and MySQL. It provides a user-friendly interface to manage student records efficiently.

📌 Project Overview

The Student Management System is designed to simplify student information management. It allows users to add, view, search, update and delete student records through a graphical user interface connected to a MySQL database.

🚀 Key Features

➕ Add new student records.

📋 View all student records.

🔍 Search students by Student ID.

✏️ Update student information.

🗑️ Delete student records.

🗄️ MySQL database connectivity.

🖥️ Graphical user interface.

📊 Display student information in a table.

🛠️ Technologies Used

Technology

Purpose

Python

Backend programming

CustomTkinter

Graphical user interface

MySQL

Database management

MySQL Connector

Database connectivity

Git

Version control

GitHub

Project hosting

VS Code

Development environment

📂 Project Structure

Student-Management-System/
│
├── main.py
├── database.py
├── student.py
├── gui.py
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Installation and Setup

Step 1: Clone the repository

git clone https://github.com/bhargav142006-tech/Student-Management-System.git

Step 2: Open the project

cd Student-Management-System

Step 3: Install dependencies

pip install -r requirements.txt

Step 4: Configure MySQL

Start MySQL using XAMPP.

Open phpMyAdmin and execute:

CREATE DATABASE student_db;

USE student_db;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT,
    department VARCHAR(50),
    email VARCHAR(100)
);

Step 5: Configure database connection

Update the database settings in database.py according to your local MySQL configuration.

Never publish private database credentials.

Step 6: Run the application

python gui.py

🎯 Project Objectives

Understand Python application development.

Learn Python and MySQL connectivity.

Implement CRUD operations.

Develop a graphical user interface.

Understand real-world database management.

🔮 Future Enhancements

User login and authentication.

Student attendance management.

Export student records to Excel and PDF.

Advanced search and filtering.

Dashboard with student statistics.

Database backup and restore.

👨‍💻 Developer

Developed by: Bhargav

GitHub: https://github.com/bhargav142006-tech

Project Repository: https://github.com/bhargav142006-tech/Student-Management-System

📜 License

This project is developed for educational and learning purposes.

## 📸 Application Screenshots

Explore the different modules of the Student Management System.

### 🏠 1. Dashboard
The main interface displaying the application overview and student statistics.

![Dashboard](screenshot/dashboard.png)

### ➕ 2. Add Student
Add new student details, including name, age, department and email.

![Add Student](screenshot/add_student.png)

### 📋 3. Student Records
View and manage all registered student records in one place.

![Student Records](screenshot/student_records.png)