//Завдання 1

def circle_area(radius):
    """Обчислює площу круга."""
    return 3.14159 * radius ** 2


def rectangle_area(width, height):
    """Обчислює площу прямокутника."""
    return width * height


def triangle_area(base, height):
    """Обчислює площу трикутника."""
    return base * height / 2


def main_task1():
    figure = input("Фігура (круг, прямокутник, трикутник): ").lower()

    if figure == "круг":
        radius = float(input("Радіус: "))
        print("Площа круга:", circle_area(radius))

    elif figure == "прямокутник":
        width = float(input("Ширина: "))
        height = float(input("Висота: "))
        print("Площа прямокутника:", rectangle_area(width, height))

    elif figure == "трикутник":
        base = float(input("Основа: "))
        height = float(input("Висота: "))
        print("Площа трикутника:", triangle_area(base, height))

    else:
        print("Невідома фігура")


//Завдання 2

def is_prime(n):
    """Перевіряє, чи є число простим."""
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def divisors(n):
    """Повертає список усіх дільників числа."""
    result = []

    for i in range(1, n + 1):
        if n % i == 0:
            result.append(i)

    return result


def digit_sum(n):
    """Обчислює суму цифр числа."""
    total = 0

    while n > 0:
        total += n % 10
        n //= 10

    return total


def main_task2():
    n = int(input("Введіть натуральне число: "))

    print("Просте число:", "так" if is_prime(n) else "ні")
    print("Дільники:", divisors(n))
    print("Сума цифр:", digit_sum(n))


//Завдання 3

def average(grades):
    """Повертає середній бал."""
    return sum(grades) / len(grades)


def minimum(grades):
    """Повертає мінімальну оцінку."""
    return min(grades)


def maximum(grades):
    """Повертає максимальну оцінку."""
    return max(grades)


def count_above(grades, value):
    """Рахує оцінки, більші за заданий поріг."""
    count = 0

    for grade in grades:
        if grade > value:
            count += 1

    return count


def main_task3():
    grades = [10, 8, 12, 9, 11]
    value = int(input("Введіть поріг: "))

    print("Оцінки:", grades)
    print("Середній бал:", average(grades))
    print("Мінімальна:", minimum(grades))
    print("Максимальна:", maximum(grades))
    print(f"Вище {value}:", count_above(grades, value))


//Завдання 4

def check_length(password):
    """Перевіряє мінімальну довжину пароля."""
    return len(password) >= 8


def check_digit(password):
    """Перевіряє наявність цифри."""
    return any(char.isdigit() for char in password)


def check_upper(password):
    """Перевіряє наявність великої літери."""
    return any(char.isupper() for char in password)


def check_lower(password):
    """Перевіряє наявність малої літери."""
    return any(char.islower() for char in password)


def check_special(password):
    """Перевіряє наявність спеціального символу."""
    return any(not char.isalnum() for char in password)


def validate_password(password):
    """Перевіряє пароль і повертає результат та список помилок."""
    errors = []

    if not check_length(password):
        errors.append("довжина менше 8 символів")

    if not check_digit(password):
        errors.append("немає цифри")

    if not check_upper(password):
        errors.append("немає великої літери")

    if not check_lower(password):
        errors.append("немає малої літери")

    if not check_special(password):
        errors.append("немає спеціального символу")

    return len(errors) == 0, errors


def main_task4():
    password = input("Введіть пароль: ")

    is_valid, errors = validate_password(password)

    if is_valid:
        print("Пароль надійний!")
    else:
        print("Пароль не відповідає вимогам.")
        print("Не виконано:")

        for error in errors:
            print("-", error)



def main():
    main_task1()
    # main_task2()
    # main_task3()
    # main_task4()


if __name__ == "__main__":
    main()
