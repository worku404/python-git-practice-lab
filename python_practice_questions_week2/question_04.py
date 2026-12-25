def get_grade(student_grades, student_name):
    try:
        return student_grades[student_name]

    except KeyError:
        return "Student not found in the system"


student_grades = {
    "Abel": 92,
    "Almaz": 95,
    "Selam": 100
}

result = get_grade(student_grades, "Abel")
print(result)

result = get_grade(student_grades, "Mark")
print(result)