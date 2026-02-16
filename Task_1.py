# Task 1: Create a Dictionary of Student Marks
student = {"Aman": 80, "Karan": 90, "Priya": 95}

name = input("Enter the student's name: ")
if name in student:
    print(f"{name}'s marks: {student[name]}")
else:
    print("Student Not Found.")