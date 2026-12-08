def add(*arg):
    sum = 0
    for n in arg:
        sum = sum + n
    return sum


#print(add(3,5,6))

def calculate(n, **kwargs):
    n += kwargs["add"]
    n *= kwargs["multiply"]
    return n

#print(calculate(2, add=3, multiply=5))

class Car:

    def __init__(self, **kw):
        self.make = kw.get("make")
        self.model = kw.get("model")
        self.colour = kw.get("colour")
        self.seat = kw.get("seat")

my_car = Car(make="Nissan")
print(my_car.make)
print(my_car.model)