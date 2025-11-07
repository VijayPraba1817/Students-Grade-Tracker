# We are building a Student Grade Tracking System using Python

students = []

n = int(input("Enter number of students: "))
for i in range(n):
    name = input(f"\nEnter name of the student{i+1}: ")
    marks = int(input(f"Enter marks of {name}: "))
    students.append((name,marks))

# Displaying the results

print("\n--- Student Grade Tracker ---")
for name,marks in students:
    if marks >= 90:
        print(f"{name} Grade: A")
    elif marks >= 80:
        print(f"{name} Grade: B")
    elif marks >= 70:
        print(f"{name} Grade: C")
    elif marks >= 60:
        print(f"{name} Grade: D")
    else:
        print(f"{name} Grade: F")

average = sum(marks for _, marks in students)/n
print(f"Average Marks: {average}")