
students = [
    {
        "roll_no": 1101,
        "Name": "Rohit",
        "Branch": "Data Science",
        "Python": 89,
        "SQL": 85,
        "Excel": 98,
        "PowerBi": 99
    },
    {
        "roll_no": 1102,
        "Name": "Mohit",
        "Branch": "Data Science",
        "Python": 81,
        "SQL": 89,
        "Excel": 94,
        "PowerBi": 96
    },
    {
        "roll_no": 1103,
        "Name": "Amit",
        "Branch": "Data Science",
        "Python": 75,
        "SQL": 65,
        "Excel": 80,
        "PowerBi": 85
    }
]


# Calculate Total Marks
def total_marks(student):
    total = (
        student["Python"] +
        student["SQL"] +
        student["Excel"] +
        student["PowerBi"]
    )
    return total


# Calculate Average
def average(student):
    return total_marks(student) / 4


# Calculate Percentage
def percentage(student):
    return (total_marks(student) / 400) * 100


# Check Pass or Fail
def check_result(student):
    subjects = ["Python", "SQL", "Excel", "PowerBi"]

    for subject in subjects:
        if student[subject] < 40:
            return "Fail"

    return "Pass"


# Calculate Grade
def grade(student):
    if check_result(student) == "Fail":
        return "Fail"

    avg = average(student)

    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B+"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


# Find Highest Scorer
def highest_scorer(students):
    return max(students, key=total_marks)


# Display Student Records
print("=" * 45)
print("       STUDENT PERFORMANCE RECORD")
print("=" * 45)

for student in students:

    print("\nRoll No:", student["roll_no"])
    print("Name:", student["Name"])
    print("Branch:", student["Branch"])

    print("Total Marks:", total_marks(student))
    print("Average Marks:", average(student))
    print("Percentage:", percentage(student), "%")

    print("Result:", check_result(student))
    print("Grade:", grade(student))

    print("-" * 45)


# Display Topper
topper = highest_scorer(students)

print("\nTOPPER OF THE CLASS")
print("Name:", topper["Name"])
print("Roll No:", topper["roll_no"])
print("Total Marks:", total_marks(topper))
print("=" * 45)
