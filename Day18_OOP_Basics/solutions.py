"""
Day 18 - Solutions: OOP Basics
Run: python solutions.py
"""

# Exercise 1 - a simple class with __init__
print("\n--- Exercise 1 ---")


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages


b1 = Book("Dune", "Frank Herbert", 412)
b2 = Book("Emma", "Jane Austen", 474)
print(b1.title, b1.pages)
print(b2.title, b2.pages)

# Exercise 2 - methods that use attributes
print("\n--- Exercise 2 ---")


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


r = Rectangle(4, 3)
print("Area:", r.area())
print("Perimeter:", r.perimeter())

# Exercise 3 - methods that change attributes
print("\n--- Exercise 3 ---")


class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def decrement(self):
        if self.value > 0:          # never below 0
            self.value -= 1

    def reset(self):
        self.value = 0


c = Counter()
for _ in range(3):
    c.increment()
c.decrement()
print(c.value)
for _ in range(5):
    c.decrement()
print(c.value)
c.reset()
print(c.value)

# Exercise 4 - __str__ and __repr__
print("\n--- Exercise 4 ---")


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"


p = Point(3, 4)
print(p)
print(repr(p))
print([p, Point(0, 0)])          # lists use __repr__

# Exercise 5 - class attributes
print("\n--- Exercise 5 ---")


class Employee:
    company = "PyCorp"
    headcount = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.headcount += 1      # via the CLASS, so it is shared

    def raise_salary(self, percent):
        self.salary = self.salary * (1 + percent / 100)


staff = [Employee("Ana", 50000), Employee("Bob", 42000), Employee("Chen", 61000)]
staff[0].raise_salary(10)
print(Employee.company, Employee.headcount)
print(staff[0].name, round(staff[0].salary, 2))

# Exercise 6 - conversion methods
print("\n--- Exercise 6 ---")


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    def to_kelvin(self):
        return self.celsius + 273.15

    def is_freezing(self):
        return self.celsius <= 0


for value in [-5, 25]:
    t = Temperature(value)
    print(f"{t.celsius} C = {t.to_fahrenheit()} F = {t.to_kelvin():.2f} K, "
          f"freezing: {t.is_freezing()}")

# Exercise 7 - list created in __init__ (not shared)
print("\n--- Exercise 7 ---")


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []              # each playlist has its own list

    def add(self, song):
        self.songs.append(song)

    def remove(self, song):
        if song in self.songs:
            self.songs.remove(song)
        else:
            print("Not found:", song)

    def __str__(self):
        return f"{self.name}: {len(self.songs)} songs"


chill = Playlist("Chill")
party = Playlist("Party")
chill.add("Song A")
chill.add("Song B")
print(chill)
print(party)
chill.remove("Song X")
chill.remove("Song A")
print(chill)

# Exercise 8 - two names, one object
print("\n--- Exercise 8 ---")
c = Counter()
d = c                    # same object
d.value = 99
print(c.value, c is d)


def reset_obj(obj):
    obj.value = 0        # changes the caller's object


reset_obj(c)
print(d.value)

# Exercise 9 - objects interacting + exceptions
print("\n--- Exercise 9 ---")


class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def spend(self, amount):
        if amount > self.balance:
            raise ValueError("Not enough money")
        self.balance -= amount

    def pay(self, amount, other):
        self.spend(amount)           # raises if not enough - then nothing moves
        other.balance += amount


ana = Wallet("Ana", 50)
bob = Wallet("Bob", 10)
ana.pay(20, bob)
print(f"Ana: {ana.balance} | Bob: {bob.balance}")
try:
    bob.spend(100)
except ValueError as error:
    print("Error:", error)

# Exercise 10 - Book and Member interact
print("\n--- Exercise 10 ---")


class LibraryBook:
    def __init__(self, title):
        self.title = title
        self.available = True


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed = []

    def borrow(self, book):
        if not book.available:
            print(f"{book.title} is not available")
            return
        book.available = False
        self.borrowed.append(book)

    def return_book(self, book):
        if book in self.borrowed:
            self.borrowed.remove(book)
            book.available = True


dune = LibraryBook("Dune")
ana_m, bob_m = Member("Ana"), Member("Bob")
ana_m.borrow(dune)
bob_m.borrow(dune)
ana_m.return_book(dune)
bob_m.borrow(dune)
for member in [ana_m, bob_m]:
    print(f"{member.name}: {[b.title for b in member.borrowed]}")

# Exercise 11 - Student and Classroom
print("\n--- Exercise 11 ---")


class Student:
    def __init__(self, name):
        self.name = name
        self.grades = {}

    def add_grade(self, subject, score):
        if not 0 <= score <= 100:
            raise ValueError(f"Score must be 0-100, got {score}")
        self.grades[subject] = score

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)

    def __str__(self):
        return f"{self.name}: avg {self.average():.1f}"


class Classroom:
    def __init__(self):
        self.students = []

    def add(self, student):
        self.students.append(student)

    def best_student(self):
        return max(self.students, key=lambda s: s.average())

    def class_average(self):
        return sum(s.average() for s in self.students) / len(self.students)


data = {
    "Ana": {"math": 90, "art": 85},
    "Bob": {"math": 70, "art": 95, "music": 80},
    "Chen": {"math": 100},
}
room = Classroom()
for name, grades in data.items():
    student = Student(name)
    for subject, score in grades.items():
        student.add_grade(subject, score)
    room.add(student)

for student in room.students:
    print(student)
print("Best:", room.best_student().name)
print(f"Class average: {room.class_average():.1f}")

# Exercise 12 - Cart with discounts
print("\n--- Exercise 12 ---")


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart:
    DISCOUNTS = {"SAVE10": ("percent", 10), "FLAT5": ("flat", 5)}   # class attribute

    def __init__(self):
        self.lines = {}                     # name -> [product, qty]

    def add(self, product, qty=1):
        if product.name in self.lines:
            self.lines[product.name][1] += qty
        else:
            self.lines[product.name] = [product, qty]

    def remove(self, name):
        self.lines.pop(name, None)

    def item_count(self):
        return sum(qty for _, qty in self.lines.values())

    def subtotal(self):
        return sum(product.price * qty for product, qty in self.lines.values())

    def total(self, discount_code=None):
        amount = self.subtotal()
        kind, value = self.DISCOUNTS.get(discount_code, (None, 0))
        if kind == "percent":
            amount *= 1 - value / 100
        elif kind == "flat":
            amount = max(0, amount - value)
        return amount


cart = Cart()
pen = Product("Pen", 2.5)
cart.add(Product("Book", 15.0), 2)
cart.add(pen, 3)
cart.add(pen)
cart.add(Product("Mug", 9.0))
cart.remove("Mug")
print("Items:", cart.item_count())
print(f"Subtotal: {cart.subtotal():.2f}")
for code in ["SAVE10", "FLAT5", "BADCODE"]:
    print(f"With {code}: {cart.total(code):.2f}")
