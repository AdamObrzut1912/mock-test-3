import re

def f(numbers):
    regX = r"^[+-]?[1-7a-dA-D]+$"
    counter = 0
    for i in numbers:
        if re.match(regX, i):
            counter += 1
    return counter


print(f(["A15", "-31", "7abC", "+D1", "-g4"]))
print(f(["A05", "-3+1", "7ab8C", "+Bb7", "-22c55"]))