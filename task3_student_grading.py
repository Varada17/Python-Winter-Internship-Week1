# Task 3: Student Marks and Grading System

print("===== STUDENT RESULT CALCULATOR =====")

marks = []

# Accept marks for five subjects
for i in range(1, 6):
    mark = float(input(f"Enter marks for Subject {i}: "))

    if mark < 0 or mark > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        break

    marks.append(mark)

# Calculate result if all five marks are valid
if len(marks) == 5:

    total = sum(marks)
    percentage = total / 5

    # Assign grade
    if percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "Fail"

    # Display result
    print("\n===== STUDENT RESULT =====")
    print("Total Marks:", total, "/ 500")
    print("Percentage:", percentage, "%")
    print("Grade:", grade)
