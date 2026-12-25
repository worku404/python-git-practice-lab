grades = {
    "John": "A",
    "Sara": "B",
    "Musa": "A"
}

new_grades = {}

for name, grade in grades.items():
    if grade in new_grades:
        new_grades[grade].append(name)
    else:
        new_grades[grade] = [name]

print(new_grades)