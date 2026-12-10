
//приклад 1
class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


person = Person("Ivan")
print(person.name)


//приклад 2

class Student(Person):
    pass


class Teacher(Person):
    pass


student = Student("Anna")
teacher = Teacher("Olena")

print(student.name)
print(teacher.name)


//приклад 3

class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group


student = Student("Anna", "IT-10")
print(student.name, student.group)


//приклад 4

person = Person("Ivan")
print(person.info())


//приклад 5

class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


//приклад 6

people = [
    Person("Ivan"),
    Student("Anna", "IT-10"),
    Teacher("Olena", "Python")
]

for person in people:
    print(person.info())


//приклад 7

class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []


teacher = Teacher("Olena", "Python")
course = Course("Основи Python", teacher)


//приклад 8

class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        self.students.append(student)


course = Course("Python", teacher)
course.add_student(Student("Anna", "IT-10"))
course.add_student(Student("Ivan", "IT-10"))


//приклад 9

def remove_student(self, name):
    for student in self.students:
        if student.name.lower() == name.lower():
            self.students.remove(student)
            return True
    return False


//приклад 10

def find_student(self, name):
    for student in self.students:
        if student.name.lower() == name.lower():
            return student
    return None


student = course.students[0]

if student:
    print(student.info())
else:
    print("Учня не знайдено.")


//приклад 11

def average_rating(self):
    if len(self.students) == 0:
        return 0

    total = 0

    for student in self.students:
        total += student.average()

    return total / len(self.students)

//приклад 12

while True:
    print("\n1 - Додати студента")
    print("2 - Показати студентів")
    print("3 - Знайти студента")
    print("0 - Вихід")

    choice = input("Ваш вибір: ")

    if choice == "1":
        name = input("ПІБ: ")
        group = input("Група: ")
        course.add_student(Student(name, group))

    elif choice == "2":
        for student in course.students:
            print(student.info())

    elif choice == "3":
        name = input("ПІБ для пошуку: ")

        found = None

        for student in course.students:
            if student.name.lower() == name.lower():
                found = student
                break

        if found:
            print(found.info())
        else:
            print("Учня не знайдено.")

    elif choice == "0":
        break

    else:
        print("Невідомий пункт меню.")
