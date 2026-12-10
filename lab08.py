
//Завдання 1

try:
    a = float(input("A: "))
    b = float(input("B: "))

    operation = input("Операція (+, -, *, /): ")

    if operation == "+":
        result = a + b
        print("Результат:", result)

    elif operation == "-":
        result = a - b
        print("Результат:", result)

    elif operation == "*":
        result = a * b
        print("Результат:", result)

    elif operation == "/":
        if b == 0:
            raise ZeroDivisionError
        result = a / b
        print("Результат:", result)

    else:
        print("Помилка: невідома операція.")

except ValueError:
    print("Помилка: потрібно ввести числа.")
except ZeroDivisionError:
    print("Помилка: на нуль ділити не можна.")


//Завдання 2

def input_grade():
    while True:
        try:
            grade = int(input("Оцінка: "))

            if grade < 1 or grade > 12:
                raise ValueError("Оцінка повинна бути від 1 до 12.")

            return grade

        except ValueError as error:
            if str(error) == "invalid literal for int() with base 10":
                print("Помилка: потрібно ввести ціле число.")
            else:
                print("Помилка:", error)


grade = input_grade()
print("Прийнято:", grade)


//Завдання 3

students = [
    "Anna",
    "Ivan",
    "Olha",
    "Petro",
    "Maria"
]

subjects = {
    "математика": 11,
    "українська": 10,
    "англійська": 12,
    "історія": 9
}

print("1 - Знайти учня за індексом")
print("2 - Знайти оцінку за предметом")

try:
    choice = int(input("Ваш вибір: "))

    if choice == 1:
        try:
            index = int(input("Індекс учня: "))
            print("Учень:", students[index])

        except ValueError:
            print("Помилка: індекс повинен бути числом.")

        except IndexError:
            print("Помилка: учня з таким індексом немає.")

    elif choice == 2:
        subject = input("Назва предмета: ")

        try:
            print("Оцінка:", subjects[subject])

        except KeyError:
            print("Помилка: такого предмета немає.")

    else:
        print("Помилка: невідомий пункт меню.")

except ValueError:
    print("Помилка: потрібно ввести номер пункту меню.")


//Завдання 4

valid_records = []
skipped = 0

try:
    with open("students.txt", "r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            parts = line.split(";")

            if len(parts) != 2 or not parts[0].strip():
                print(
                    f"Рядок {line_number} пропущено: "
                    "неправильна структура запису."
                )
                skipped += 1
                continue

            name = parts[0].strip()

            try:
                score = int(parts[1].strip())

            except ValueError:
                print(
                    f"Рядок {line_number} пропущено: "
                    "бал не є числом."
                )
                skipped += 1
                continue

            if score < 0 or score > 100:
                print(
                    f"Рядок {line_number} пропущено: "
                    "бал поза діапазоном."
                )
                skipped += 1
                continue

            valid_records.append((name, score))

    valid_records.sort(key=lambda record: record[1], reverse=True)

    with open("report.txt", "w", encoding="utf-8") as report:
        for name, score in valid_records:
            report.write(f"{name};{score}\n")

    print("Правильних записів:", len(valid_records))
    print("Пропущено:", skipped)
    print("Створено report.txt")

except FileNotFoundError:
    print("Помилка: файл students.txt не знайдено.")
