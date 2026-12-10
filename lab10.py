//Завдання 1

class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group
        self.grades = []

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"

    def add_grade(self, grade):
        if not isinstance(grade, int) or not 1 <= grade <= 12:
            raise ValueError("Оцінка повинна бути від 1 до 12.")

        self.grades.append(grade)

    def average(self):
        if len(self.grades) == 0:
            return 0

        return sum(self.grades) / len(self.grades)


student1 = Student("Anna Ivanenko", "IT-10")
student2 = Student("Ivan Petrenko", "IT-11")

print(student1.info())
print(student2.info())


//Завдання 2

class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


people = [
    Person("Ivan Komarov"),
    student1,
    student2,
    Teacher("Olena Kovalenko", "Python")
]

print("\nІнформація про людей:")

for person in people:
    print(person.info())


//Завдання 3

class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        for existing in self.students:
            if existing.name.lower() == student.name.lower():
                print("Такий студент вже існує.")
                return False

        self.students.append(student)
        return True

    def remove_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                return True

        return False

    def show_students(self):
        print(f"\nКурс: {self.title}")
        print(f"Викладач: {self.teacher.name}")
        print("Студенти:")

        if not self.students:
            print("Список студентів порожній.")
            return

        for i, student in enumerate(self.students, 1):
            print(f"{i}. {student.info()}")

demo_teacher = Teacher("Olena Kovalenko", "Python")
demo_course = Course("Python", demo_teacher)

demo_students = [
    Student("Anna Ivanenko", "IT-10"),
    Student("Ivan Petrenko", "IT-10"),
    Student("Maria Shevchenko", "IT-11"),
    Student("Oleh Bondar", "IT-11")
]

for student in demo_students:
    demo_course.add_student(student)

demo_course.remove_student("Ivan Petrenko")
demo_course.show_students()


//Завдання 4

class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        for existing in self.students:
            if existing.name.lower() == student.name.lower():
                print("Такий студент вже існує.")
                return False

        self.students.append(student)
        return True

    def remove_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                return True

        return False

    def find_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student

        return None

    def add_grade_to_student(self, name, grade):
        student = self.find_student(name)

        if student is None:
            print("Студента не знайдено.")
            return False

        try:
            student.add_grade(grade)
            print("Оцінку успішно додано.")
            return True

        except ValueError as error:
            print(error)
            return False

    def show_students(self):
        print(f"\nКурс: {self.title}")
        print(f"Викладач: {self.teacher.name}")
        print("Студенти:")

        if not self.students:
            print("Список студентів порожній.")
            return

        for i, student in enumerate(self.students, 1):
            print(f"{i}. {student.info()}")

    def show_rating(self):
        print("\nРейтинг студентів:")

        if not self.students:
            print("Студентів поки немає.")
            return

        sorted_students = sorted(
            self.students,
            key=lambda student: student.average(),
            reverse=True
        )

        for i, student in enumerate(sorted_students, 1):
            print(
                f"{i}. {student.name} - "
                f"середній бал: {student.average():.2f}"
            )



def save_data(course):
    try:
        with open("course_data.txt", "w", encoding="utf-8") as file:
            for student in course.students:
                grades = ",".join(
                    str(grade) for grade in student.grades
                )

                file.write(
                    f"{student.name};{student.group};{grades}\n"
                )

        print("Дані успішно збережено.")

    except OSError as error:
        print(f"Помилка збереження файлу: {error}")



def load_data(course):
    try:
        with open("course_data.txt", "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, 1):
                if not line.strip():
                    continue

                try:
                    parts = line.rstrip("\n").split(";")

                    if len(parts) != 3:
                        raise ValueError("Неправильний формат рядка.")

                    name, group, grades_text = parts

                    if not name.strip() or not group.strip():
                        raise ValueError("Порожнє ім'я або група.")

                    student = Student(name, group)

                    if grades_text:
                        for grade_text in grades_text.split(","):
                            student.add_grade(int(grade_text))

                    if not course.add_student(student):
                        print(
                            f"Рядок {line_number}: "
                            "повторний студент пропущений."
                        )

                except (ValueError, TypeError) as error:
                    print(
                        f"Помилка у рядку {line_number}: {error}"
                    )

        print("Завантаження даних завершено.")

    except FileNotFoundError:
        print("Файл ще не існує. Починаємо з порожнього списку.")

    except (OSError, UnicodeError) as error:
        print(f"Помилка читання файлу: {error}")



teacher = Teacher("Olena Kovalenko", "Python")
course = Course("Python", teacher)

load_data(course)


while True:
    print("\n========== НАВЧАЛЬНИЙ КУРС ==========")
    print("1 - Показати курс")
    print("2 - Додати студента")
    print("3 - Видалити студента")
    print("4 - Знайти студента")
    print("5 - Виставити оцінку")
    print("6 - Показати рейтинг")
    print("7 - Зберегти дані")
    print("0 - Вихід")

    choice = input("Ваш вибір: ")

    if choice == "1":
        course.show_students()

    elif choice == "2":
        name = input("Введіть ПІБ студента: ")
        group = input("Введіть групу: ")

        if not name.strip() or not group.strip():
            print("ПІБ та група не можуть бути порожніми.")
        else:
            student = Student(name.strip(), group.strip())
            course.add_student(student)

    elif choice == "3":
        name = input("Введіть ПІБ студента для видалення: ")

        if course.remove_student(name):
            print("Студента успішно видалено.")
        else:
            print("Студента не знайдено.")

    elif choice == "4":
        name = input("Введіть ПІБ для пошуку: ")
        student = course.find_student(name)

        if student:
            print(student.info())
            print("Оцінки:", student.grades)
            print(f"Середній бал: {student.average():.2f}")
        else:
            print("Студента не знайдено.")

    elif choice == "5":
        name = input("Введіть ПІБ студента: ")

        try:
            grade = int(input("Введіть оцінку від 1 до 12: "))
            course.add_grade_to_student(name, grade)

        except ValueError:
            print("Помилка! Потрібно ввести ціле число.")

    elif choice == "6":
        course.show_rating()

    elif choice == "7":
        save_data(course)

    elif choice == "0":
        save_data(course)
        print("Програму завершено.")
        break

    else:
        print("Невідомий пункт меню. Спробуйте ще раз.")
