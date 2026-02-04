"""
TODO:
Dictionary of students -> grades
Print averages
"""
students = {
    "student1": {"grade1":90, "grade2":105,"grade3": 80},
    "student2": {"grade1":87, "grade2":95,"grade3": 90},
    "student3": {"grade1":70, "grade2":99,"grade3": 82},
}
for student in students:
    sum=0
    for grade in students[student]:
        sum+=students[student][grade]
    print(sum/3)
