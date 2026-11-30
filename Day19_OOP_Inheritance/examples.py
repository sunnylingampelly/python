"""
Day 19 - OOP Part 2: Inheritance, Polymorphism, Encapsulation, Abstract Classes
Run:  python examples.py
"""

import json
from abc import ABC, abstractmethod
import math


# ------------------------------------------------------------------
print("\n=== 1. Basic inheritance ===")
# ------------------------------------------------------------------
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

    def speak(self):
        print(f"{self.name} makes a sound.")


class Dog(Animal):  # Dog gets everything Animal has
    def fetch(self):  # plus a new method
        print(f"{self.name} fetches the ball!")


rex = Dog("Rex")
rex.eat()     # inherited
rex.speak()   # inherited
rex.fetch()   # Dog's own
print("isinstance(rex, Animal):", isinstance(rex, Animal))
print("issubclass(Dog, Animal):", issubclass(Dog, Animal))
print("issubclass(Animal, Dog):", issubclass(Animal, Dog))


# ------------------------------------------------------------------
print("\n=== 2. super() and __init__ ===")
# ------------------------------------------------------------------
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def describe(self):
        return f"{self.name} earns {self.salary}"

    def monthly_pay(self):
        return self.salary


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)  # parent sets name + salary
        self.language = language        # child adds its own attribute


dev = Developer("Ana", 5000, "Python")
print(dev.describe())
print("Language:", dev.language)


# ------------------------------------------------------------------
print("\n=== 3. Method overriding (replace and extend) ===")
# ------------------------------------------------------------------
class Cat(Animal):
    def speak(self):  # REPLACE the parent's version
        print(f"{self.name} says Meow")


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def monthly_pay(self):  # EXTEND the parent's version
        return super().monthly_pay() + self.bonus


Cat("Tom").speak()
for person in [Employee("Tom", 3000), Manager("Lia", 6000, 1500)]:
    print(f"{person.name}: {person.monthly_pay()}")


# ------------------------------------------------------------------
print("\n=== 4. Multiple inheritance ===")
# ------------------------------------------------------------------
class Flyer:
    def move(self):
        return "flying"

    def fly(self):
        return "I can fly"


class Swimmer:
    def move(self):
        return "swimming"

    def swim(self):
        return "I can swim"


class Duck(Flyer, Swimmer):
    pass


d = Duck()
print(d.fly(), "|", d.swim())
print("Duck.move() ->", d.move(), "(Flyer is first in the list)")
print("MRO:", [c.__name__ for c in Duck.__mro__])


# ------------------------------------------------------------------
print("\n=== 5. The diamond and super() following the MRO ===")
# ------------------------------------------------------------------
class Base:
    def hello(self):
        print("  Base")


class Left(Base):
    def hello(self):
        print("  Left")
        super().hello()


class Right(Base):
    def hello(self):
        print("  Right")
        super().hello()


class Bottom(Left, Right):
    def hello(self):
        print("  Bottom")
        super().hello()


Bottom().hello()  # Base runs only once!
print("MRO:", [c.__name__ for c in Bottom.__mro__])


# ------------------------------------------------------------------
print("\n=== 6. Mixins ===")
# ------------------------------------------------------------------
class JsonMixin:
    def to_json(self):
        return json.dumps(self.__dict__)


class ReprMixin:
    def __repr__(self):
        fields = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{type(self).__name__}({fields})"


class Product(JsonMixin, ReprMixin):
    def __init__(self, name, price):
        self.name = name
        self.price = price


pen = Product("Pen", 1.5)
print(pen.to_json())
print(repr(pen))


# ------------------------------------------------------------------
print("\n=== 7. Polymorphism with a Shape hierarchy ===")
# ------------------------------------------------------------------
class Shape:
    def area(self):
        return 0

    def describe(self):
        # uses self.area() -> each child's own version is called
        return f"{type(self).__name__} with area {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h


class Square(Rectangle):  # a square IS a rectangle with equal sides
    def __init__(self, side):
        super().__init__(side, side)


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2


shapes = [Rectangle(2, 3), Square(4), Circle(1)]
for s in shapes:
    print(s.describe())
print("Total area:", round(sum(s.area() for s in shapes), 2))


# ------------------------------------------------------------------
print("\n=== 8. Duck typing ===")
# ------------------------------------------------------------------
class RealDuck:
    def quack(self):
        return "Quack!"


class Robot:  # not related to RealDuck at all
    def quack(self):
        return "Beep-quack!"


def make_it_quack(thing):
    return thing.quack()  # only needs a .quack() method


for thing in [RealDuck(), Robot()]:
    print(type(thing).__name__, "->", make_it_quack(thing))

# Built-in duck typing: len() works on anything with __len__
print("len works on:", len("abc"), len([1, 2]), len({"a": 1}))


# ------------------------------------------------------------------
print("\n=== 9. Encapsulation: _protected and __private ===")
# ------------------------------------------------------------------
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner          # public
        self._history = []          # protected (convention)
        self.__balance = balance    # private (name mangled)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self._history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Not enough money")
        self.__balance -= amount
        self._history.append(("withdraw", amount))

    def get_balance(self):
        return self.__balance


acc = BankAccount("Sam", 100)
acc.deposit(50)
acc.withdraw(30)
print("Balance:", acc.get_balance())
print("History:", acc._history)
try:
    print(acc.__balance)
except AttributeError as e:
    print("AttributeError:", e)
print("Mangled name still works:", acc._BankAccount__balance)
try:
    acc.withdraw(1000)
except ValueError as e:
    print("ValueError:", e)


# ------------------------------------------------------------------
print("\n=== 10. Composition (has-a) ===")
# ------------------------------------------------------------------
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        return f"Engine ({self.horsepower} hp) started"


class ElectricEngine:
    def start(self):
        return "Electric motor humming silently"


class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine  # Car HAS an engine (any object with .start())

    def start(self):
        return f"{self.brand}: {self.engine.start()}"


print(Car("Toyota", Engine(120)).start())
print(Car("Tesla", ElectricEngine()).start())  # swap parts easily


# ------------------------------------------------------------------
print("\n=== 11. Abstract base classes: payment methods ===")
# ------------------------------------------------------------------
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        """Every payment method must implement this."""

    def receipt(self, amount):  # concrete, shared by all children
        return f"Paid {amount:.2f} using {type(self).__name__}"


class CreditCard(PaymentMethod):
    def __init__(self, number):
        self.number = number

    def pay(self, amount):
        return f"Charging card ending {self.number[-4:]}: {amount:.2f}"


class PayPal(PaymentMethod):
    def __init__(self, email):
        self.email = email

    def pay(self, amount):
        return f"PayPal payment from {self.email}: {amount:.2f}"


for method in [CreditCard("1234567812345678"), PayPal("me@mail.com")]:
    print(method.pay(25))
    print(method.receipt(25))

try:
    PaymentMethod()
except TypeError as e:
    print("TypeError:", e)


class Cash(PaymentMethod):
    pass  # forgot pay()


try:
    Cash()
except TypeError as e:
    print("TypeError:", e)


# ------------------------------------------------------------------
print("\n=== 12. Full example: payroll system ===")
# ------------------------------------------------------------------
class Worker(ABC):
    def __init__(self, name, emp_id):
        self.name = name
        self._emp_id = emp_id

    @abstractmethod
    def monthly_pay(self):
        ...

    def __str__(self):
        return f"{type(self).__name__}({self.name}) -> {self.monthly_pay():.2f}"


class SalariedDev(Worker):
    def __init__(self, name, emp_id, salary):
        super().__init__(name, emp_id)
        self.salary = salary

    def monthly_pay(self):
        return self.salary


class TeamLead(SalariedDev):
    def __init__(self, name, emp_id, salary, bonus):
        super().__init__(name, emp_id, salary)
        self.bonus = bonus

    def monthly_pay(self):
        return super().monthly_pay() + self.bonus


class Contractor(Worker):
    def __init__(self, name, emp_id, hours, rate):
        super().__init__(name, emp_id)
        self.hours, self.rate = hours, rate

    def monthly_pay(self):
        return self.hours * self.rate


team = [SalariedDev("Ana", 1, 5000), TeamLead("Lia", 2, 6000, 1500), Contractor("Bob", 3, 80, 40)]
for e in team:
    print(e)
print("Total payroll:", sum(e.monthly_pay() for e in team))
print("TeamLead MRO:", [c.__name__ for c in TeamLead.__mro__])
