//Завдання 1
with open("text.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

line_count = len(lines)
word_count = 0
char_count = 0
longest_line = ""
longest_line_number = 0

for number, line in enumerate(lines, start=1):
    clean_line = line.rstrip("\n")
    word_count += len(clean_line.split())
    char_count += len(clean_line)

    if len(clean_line) > len(longest_line):
        longest_line = clean_line
        longest_line_number = number

print("ЗАВДАННЯ 1")
print("Рядків:", line_count)
print("Слів:", word_count)
print("Символів:", char_count)

if lines:
    print("Найдовший рядок №", longest_line_number)
    print("Довжина:", len(longest_line))
    print("Текст:", longest_line)
else:
    print("Файл порожній.")


//Завдання 2
fragment = input("\nВведіть фрагмент для пошуку: ").strip().casefold()
found = False

with open("text.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        if fragment and fragment in line.casefold():
            print(f"{number}: {line.strip()}")
            found = True

if not found:
    print("Збігів не знайдено.")


//Завдання 3
students = []

with open("students.txt", "r", encoding="utf-8") as file:
    for line in file:
        name, score = line.strip().split(";")
        score = int(score)

        if score > 80:
            students.append([name, score])

students.sort(key=lambda student: student[1], reverse=True)

with open("result.txt", "w", encoding="utf-8") as file:
    for name, score in students:
        print(f"{name};{score}", file=file)

print("\nЗАВДАННЯ 3")
print("Файл result.txt створено.")

for name, score in students:
    print(f"{name};{score}")


//Завдання 4
def calculate_average(grades):
    return sum(grades) / len(grades)


grades_by_student = {}

with open("grades.csv", "r", encoding="utf-8") as file:
    for line in file:
        name, subject, grade = line.strip().split(";")
        grade = int(grade)

        if name not in grades_by_student:
            grades_by_student[name] = []

        grades_by_student[name].append(grade)

student_results = []

for name, grades in grades_by_student.items():
    average = calculate_average(grades)
    student_results.append((name, len(grades), average))

student_results.sort(key=lambda item: item[2], reverse=True)

with open("report.txt", "w", encoding="utf-8") as file:
    for name, count, average in student_results:
        print(
            f"{name} — оцінок: {count} — середній бал: {average:.2f}",
            file=file
        )

    if student_results:
        best_average = student_results[0][2]
        best_students = [
            name for name, count, average in student_results
            if average == best_average
        ]

        print(
            "Найкращий результат: "
            + " та ".join(best_students)
            + f" — {best_average:.2f}",
            file=file
        )

print("\nЗАВДАННЯ 4")
print("Файл report.txt створено.")

for name, count, average in student_results:
    print(f"{name} — оцінок: {count} — середній бал: {average:.2f}")

if student_results:
    best_average = student_results[0][2]
    best_students = [
        name for name, count, average in student_results
        if average == best_average
    ]

    print("Найкращий результат:", " та ".join(best_students),
          f"— {best_average:.2f}")
