# 1
def say_hello():
    print("Привет, мир!")


say_hello()
say_hello()


# 2
def greet(name):
    print("Привет, " + name + "!")


greet("Анна")
greet("Олег")


# 3
def add(a, b):
    return a + b


result = add(3, 5)
print(result)


# 4
def greet(name="Гость"):
    print("Привет, " + name + "!")


greet("Анна")
greet()


# 5
def subtract(a, b):
    return a - b


print(subtract(10, 3))
print(subtract(b=3, a=10))


# 6
def introduce(name, city="Москва"):
    if city == "Москва":
        city = "Москвы"

    return "Меня зовут " + name + ", я из " + city


print(introduce("Анна", "Казани"))
print(introduce("Анна"))


# 7
def multiply(*numbers):
    result = 1

    for number in numbers:
        result = result * number

    return result


print(multiply(2, 3, 4))
print(multiply())


# 8
def display_info(**info):
    for key, value in info.items():
        print(key + ": " + str(value))


display_info(name="Анна", age=18, city="Москва")


# 9
def order(name, quantity=1, *extras):
    result = "Товар: " + name
    result += ", количество: " + str(quantity)

    if extras:
        result += ", дополнительные позиции: "
        result += ", ".join(extras)

    return result


print(order("Ноутбук", 2, "Мышь", "Сумка"))
print(order("Телефон"))


# 10
def profile(name, age=18, **info):
    result = []

    result.append("Имя: " + name)
    result.append("Возраст: " + str(age))

    for key, value in info.items():
        result.append(key + " - " + str(value))

    return result


print(profile("Анна", 20, city="Москва", hobby="Рисование"))
print(profile("Олег"))