//Завдання 1

numbers = [12, 3, 4, 14, -12, 5, 10, 16, -4]

positive = []
negative = []
even = []
multiple_of_3 = []

for number in numbers:
    if number > 0:
        positive.append(number)

    if number < 0:
        negative.append(number)

    if number % 2 == 0:
        even.append(number)

    if number % 3 == 0:
        multiple_of_3.append(number)

print("Додатні:", positive)
print("Від'ємні:", negative)
print("Парні:", even)
print("Кратні 3:", multiple_of_3)

print("Min:", min(numbers))
print("Max:", max(numbers))
print("Sum:", sum(numbers))
print("Average:", round(sum(numbers) / len(numbers), 2))


//Завдання 2

group1 = {"Anna", "Ivan", "Olha"}
group2 = {"Ivan", "Maksym", "Olha"}

common = group1 & group2
only_group1 = group1 - group2
only_group2 = group2 - group1
all_members = group1 | group2

print("Спільні:", sorted(common))
print("Тільки group1:", sorted(only_group1))
print("Тільки group2:", sorted(only_group2))
print("Усі:", sorted(all_members))


//Завдання 3

def add_product(products, name, price):
    products[name] = price


def find_product(products, name):
    return products.get(name, "Товар не знайдено")


def show_products(products, min_price, max_price):
    for name, price in products.items():
        if min_price <= price <= max_price:
            print(name, "—", price, "грн")


def main_task3():
    products = {
        "bread": 35,
        "milk": 48,
        "cheese": 120
    }

    add_product(products, "tea", 75)
    add_product(products, "bread", 38)

    print("Пошук товару:", find_product(products, "milk"))

    print("Товари у ціновому діапазоні:")
    show_products(products, 40, 100)


//Завдання 4

def check_grades(grades):
    if len(grades) != 5:
        return False

    for grade in grades:
        if grade < 1 or grade > 12:
            return False

    return True


def add_student(journal, name, grades):
    if check_grades(grades):
        journal[name] = grades
        print("Учня додано:", name)
    else:
        print("Помилка! Потрібно ввести 5 оцінок від 1 до 12.")


def print_journal(journal):
    for name, grades in journal.items():
        print(name + ":", *grades)


def student_average(grades):
    return sum(grades) / len(grades)


def print_averages(journal):
    for name, grades in journal.items():
        average = student_average(grades)
        print(name, "—", round(average, 1))


def print_rating(journal):
    rating = sorted(
        journal.items(),
        key=lambda student: student_average(student[1]),
        reverse=True
    )

    print("Рейтинг учнів:")

    for name, grades in rating:
        average = student_average(grades)
        print(name, "—", round(average, 1))


def best_student(journal):
    best_name = max(
        journal,
        key=lambda name: student_average(journal[name])
    )

    best_average = student_average(journal[best_name])

    print(
        "Найкращий результат:",
        best_name,
        "—",
        round(best_average, 1)
    )


def main_task4():
    group_info = ("10-IT", "2026/2027")

    journal = {
        "Anna": [10, 11, 12, 9, 10],
        "Ivan": [8, 9, 10, 11, 9]
    }

    print(group_info[0], "—", group_info[1])

    print("\nЖурнал групи:")
    print_journal(journal)

    print("\nСередній бал:")
    print_averages(journal)

    print("\nРейтинг:")
    print_rating(journal)

    print()
    best_student(journal)



def main():
  
    main_task3()
    print()
    main_task4()


if __name__ == "__main__":
    main()
