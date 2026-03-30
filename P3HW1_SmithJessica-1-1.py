# P3HW1_LastnameFirstname.py
# Your Name: Jessica Smith
# Date:
# Description: Program to collect 6 grades and calculate statistics

# Create empty list
grades = []

# Get 6 grades from user
for i in range(1, 7):
    grade = float(input(f"Enter grade for Module {i}: "))
    grades.append(grade)

# Calculations
lowest = min(grades)
highest = max(grades)
total = sum(grades)
average = total / len(grades)

# Determine letter grade
if average >= 90:
    letter = 'A'
elif average >= 80:
    letter = 'B'
elif average >= 70:
    letter = 'C'
elif average >= 60:
    letter = 'D'
else:
    letter = 'F'

# Output results
print("\n------------Results------------")
print(f"Lowest Grade: {lowest}")
print(f"Highest Grade: {highest}")
print(f"Sum of Grades: {total}")
print(f"Average: {average:.2f}")
print(f"\nYour grade is: {letter}")
