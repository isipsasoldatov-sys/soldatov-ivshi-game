# 1
def say_hi():
    print('Привет')


other = say_hi
other()

# 2
def cube(x):
    return x ** 3


other_cube = cube
print(cube(2))
print(other_cube(3))

# 3
def get_five():
    return 5


print(type(get_five))
print(type(get_five()))

# 4
def run(action):
    action()


run(say_hi)

# 5
def double(number):
    return number * 2


def apply(action, number):
    return action(number)


print(apply(double, 6))

# 6
def add_ten(number):
    return number + 10


def transform(values, action):
    result = []
    for number in values:
        result.append(action(number))
    return result


print(transform([1, 2, 3], add_ten))

# 7
def factory():
    def work():
        print('Работает')
    return work


func = factory()
func()

# 8
def make_adder(value):
    def add(number):
        return number + value
    return add


add_five = make_adder(5)
print(add_five(5))
print(add_five(7))

# 9
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count
    return counter


counter = make_counter()
print(counter())
print(counter())
print(counter())