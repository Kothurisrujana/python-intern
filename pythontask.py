def highest_average_student(students):
    highest_avg = float('-inf')
    top_student = None

    for student in students:
        grades = student["grades"]
        avg = sum(grades) / len(grades)

        if avg > highest_avg:
            highest_avg = avg
            top_student = student

    return top_student


# ---- Dictionary Input ----
students = [
    {"name": "Alice", "grades": [85, 90, 78]},
    {"name": "Bob", "grades": [92, 88, 95]},
    {"name": "Charlie", "grades": [76, 82, 80]}
]

# ---- Function Call ----
result = highest_average_student(students)

print("Student with highest average:")
print("Name:", result["name"])
print("Average:", sum(result["grades"]) / len(result["grades"]))