"""
Day 19 - Solutions: Inheritance, Polymorphism, Encapsulation, ABCs
Run:  python solutions.py
"""

import math
from abc import ABC, abstractmethod


print("\n=== Exercise 1 ===")
class Vehicle:
    def __init__(self, brand, wheels):
        self.brand = brand
        self.wheels = wheels

    def info(self):
        return f"{self.brand} has {self.wheels} wheels"


class Bike(Vehicle):
    pass  # inherits everything


b = Bike("BMX", 2)
print(b.info())


print("\n=== Exercise 2 ===")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hi, I am {self.name}"


class Student(Person):
    def __init__(self, name, age, school):
        super().__init__(name, age)  # parent sets name and age
        self.school = school


s = Student("Mia", 20, "MIT")
print(s.greet(), "-", s.school)


print("\n=== Exercise 3 ===")
class Animal:
    def speak(self):
        return "..."


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"


class Cow(Animal):
    def speak(self):
        return "Moo"


for a in [Dog(), Cat(), Cow(), Animal()]:
    print(f"{type(a).__name__}: {a.speak()}")


print("\n=== Exercise 4 ===")
print(isinstance(Dog(), Animal))
print(isinstance(Animal(), Dog))
print(issubclass(Cow, Animal))


print("\n=== Exercise 5 ===")
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def pay(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus  # extend parent


class Intern(Employee):
    def pay(self):
        return super().pay() / 2  # no __init__ needed: parent's is used


staff = [Employee("Tom", 3000), Manager("Lia", 6000, 1000), Intern("Kai", 2000)]
for p in staff:
    print(f"{p.name}: {p.pay()}")
print("Total:", sum(p.pay() for p in staff))


print("\n=== Exercise 6 ===")
class Shape:
    def area(self):
        return 0

    def perimeter(self):
        return 0


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h

    def perimeter(self):
        return 2 * (self.w + self.h)


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)  # reuse Rectangle completely


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

    def perimeter(self):
        return 2 * math.pi * self.r


shapes = [Rectangle(3, 4), Square(5), Circle(2)]
for sh in shapes:
    print(f"{type(sh).__name__} area={round(sh.area(), 2)} perimeter={round(sh.perimeter(), 2)}")
largest = max(shapes, key=lambda sh: sh.area())
print("Largest:", type(largest).__name__)


print("\n=== Exercise 7 ===")
class Thermostat:
    def __init__(self):
        self.__temperature = 20  # private -> _Thermostat__temperature

    def get_temp(self):
        return self.__temperature

    def set_temp(self, value):
        if not 10 <= value <= 30:
            raise ValueError("Temperature must be between 10 and 30")
        self.__temperature = value


t = Thermostat()
t.set_temp(25)
print(t.get_temp())
try:
    t.set_temp(50)
except ValueError as e:
    print(e)
print(t._Thermostat__temperature)


print("\n=== Exercise 8 ===")
class TextFile:
    def read(self):
        return "text from file"


class WebPage:
    def read(self):
        return "html from web"


class Database:
    def read(self):
        return "rows from db"


def load_all(sources):
    return [src.read() for src in sources]  # only needs .read()


print(load_all([TextFile(), WebPage(), Database()]))


print("\n=== Exercise 9 ===")
class A:
    def who(self):
        return "A"


class B(A):
    def who(self):
        return "B" + super().who()


class C(A):
    def who(self):
        return "C" + super().who()


class D(B, C):
    def who(self):
        return "D" + super().who()


print(D().who())  # super() in B goes to C (next in MRO), not A
print([cls.__name__ for cls in D.__mro__])


print("\n=== Exercise 10 ===")
class Battery:
    def __init__(self, capacity):
        self.capacity = capacity

    def info(self):
        return f"{self.capacity} mAh"


class Camera:
    def __init__(self, megapixels):
        self.megapixels = megapixels

    def info(self):
        return f"{self.megapixels} MP"


class Phone:
    def __init__(self, model, battery, camera):
        self.model = model
        self.battery = battery  # has-a
        self.camera = camera    # has-a

    def specs(self):
        return f"{self.model}: battery {self.battery.info()}, camera {self.camera.info()}"


p = Phone("Pixel", Battery(4500), Camera(50))
print(p.specs())


print("\n=== Exercise 11 ===")
class PaymentMethod(ABC):
    @abstractmethod
    def fee(self, amount):
        ...

    def total(self, amount):
        return round(amount + self.fee(amount), 2)


class CreditCard(PaymentMethod):
    def fee(self, amount):
        return amount * 0.02


class PayPal(PaymentMethod):
    def fee(self, amount):
        return amount * 0.03 + 0.30


class BankTransfer(PaymentMethod):
    def fee(self, amount):
        return 1.00


def checkout(method, amount):
    print(f"{type(method).__name__}: total {method.total(amount)}")


for m in [CreditCard(), PayPal(), BankTransfer()]:
    checkout(m, 100)

try:
    PaymentMethod()
except TypeError as e:
    print("Error:", str(e)[:32])


print("\n=== Exercise 12 ===")
class ZooAnimal(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def sound(self):
        ...

    @abstractmethod
    def food(self):
        ...

    def describe(self):
        return f"{self.name} ({self.age}y) says {self.sound()}, eats {self.food()}"


class Lion(ZooAnimal):
    def sound(self):
        return "Roar"

    def food(self):
        return "meat"


class Parrot(ZooAnimal):
    def sound(self):
        return "Hello!"

    def food(self):
        return "seeds"


class Snake(ZooAnimal):
    def sound(self):
        return "Hiss"

    def food(self):
        return "mice"


class Zoo:
    def __init__(self):
        self._animals = []  # the Zoo HAS animals (composition)

    def add(self, animal):
        self._animals.append(animal)

    def feeding_report(self):
        report = {}
        for a in self._animals:
            report.setdefault(a.food(), []).append(a.name)
        return report

    def oldest(self):
        return max(self._animals, key=lambda a: a.age).name


zoo = Zoo()
for animal in [Lion("Leo", 5), Parrot("Polly", 12), Snake("Sid", 3)]:
    zoo.add(animal)
    print(animal.describe())
print(zoo.feeding_report())
print("Oldest:", zoo.oldest())
