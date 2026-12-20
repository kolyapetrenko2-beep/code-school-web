python
courses = ["Python с нуля", "Веб-разработка", "Базы данных SQL"]

for number, course in enumerate(courses, start=1):
    print(f"{number}. {course}")