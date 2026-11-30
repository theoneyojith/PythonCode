def something(students, student):
    marks = students.get(student)
    print("Marks: ", marks)

students = {
    "aam": 80,
    "bam":81,
    "dam":84,
    "ram":99,
    "shyam": 95
}

something(students,"ram")