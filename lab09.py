
//Завдання 1

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def info(self):
        print(f"{self.width} x {self.height}: площа = {self.area()}, периметр = {self.perimeter()}")


r1 = Rectangle(5, 3)
r2 = Rectangle(10, 4)

r1.info()
r2.info()


//Завдання 2

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print(f"Оцінка {grade} некоректна.")

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"


student = Student("Ivan Petrenko")

student.add_grade(10)
student.add_grade(12)
student.add_grade(15)
student.add_grade(9)

print(student)


//Завдання 3

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print("Некоректна оцінка.")

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name} — {self.average():.2f}"


students = [
    Student("Anna"),
    Student("Ivan"),
    Student("Olha"),
    Student("Petro"),
    Student("Maria")
]

students[0].add_grade(10)
students[0].add_grade(11)
students[0].add_grade(11)

students[1].add_grade(9)
students[1].add_grade(10)

students[2].add_grade(12)
students[2].add_grade(11)
students[2].add_grade(11)

students[3].add_grade(8)
students[3].add_grade(9)
students[3].add_grade(10)

students[4].add_grade(12)
students[4].add_grade(12)
students[4].add_grade(10)

print("Список учнів:")

for student in students:
    print(student)

best_average = max(student.average() for student in students)

print("\nНайкращий результат:")

for student in students:
    if student.average() == best_average:
        print(student.name, "—", round(student.average(), 2))


//Завдання 4

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{self.owner}: поповнення +{amount}")
        else:
            print("Помилка: сума поповнення повинна бути більшою за 0.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Помилка: сума повинна бути більшою за 0.")
        elif amount > self.balance:
            print(f"Помилка: недостатньо коштів для -{amount}")
        else:
            self.balance -= amount
            print(f"{self.owner}: списання -{amount}")

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")


account1 = BankAccount("Ivan", 1000)
account2 = BankAccount("Olha", 700)


account1.deposit(500)
account1.withdraw(300)
account1.withdraw(2000)
account1.deposit(-100)
account1.withdraw(0)


account2.withdraw(200)
account2.deposit(100)
account2.withdraw(-50)


print("\nКінцевий стан рахунків:")

account1.info()
account2.info()
