"""
Day 19 - Exercises: Inheritance, Polymorphism, Encapsulation, ABCs
Write your code under each "# Your code here".
This file runs without errors as it is. Run:  python exercises.py
Only open solutions.py after you have really tried!
"""

from abc import ABC, abstractmethod  # you will need these later


# ------------------------------------------------------------------
# Exercise 1 🟢 Easy - Simple inheritance
# Create a class Vehicle with __init__(self, brand, wheels) and a method
# info() that returns "<brand> has <wheels> wheels".
# Create a class Bike(Vehicle) that has NO new code (just `pass`).
#   b = Bike("BMX", 2)
#   print(b.info())
# Expected output:
#   BMX has 2 wheels
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 2 🟢 Easy - super().__init__()
# Create class Person(name, age) with method greet() -> "Hi, I am <name>".
# Create class Student(Person) with an extra attribute `school`.
# Use super().__init__().
#   s = Student("Mia", 20, "MIT")
#   print(s.greet(), "-", s.school)
# Expected output:
#   Hi, I am Mia - MIT
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 3 🟢 Easy - Overriding
# Class Animal with speak() returning "...".
# Children Dog, Cat, Cow override speak() to return "Woof", "Meow", "Moo".
# Loop over [Dog(), Cat(), Cow(), Animal()] and print
# "<ClassName>: <sound>"
# Expected output:
#   Dog: Woof
#   Cat: Meow
#   Cow: Moo
#   Animal: ...
# Hint: type(obj).__name__ gives the class name.
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 4 🟢 Easy - isinstance / issubclass
# Using the classes from Exercise 3 (or new ones), print:
#   isinstance(Dog(), Animal)   -> True
#   isinstance(Animal(), Dog)   -> False
#   issubclass(Cow, Animal)     -> True
# Expected output:
#   True
#   False
#   True
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 5 🟡 Medium - Extending a method with super()
# Class Employee(name, salary) with method pay() returning salary.
# Class Manager(Employee) with an extra `bonus`; pay() returns the
# parent's pay() + bonus (use super().pay()).
# Class Intern(Employee): pay() returns HALF of the parent's pay().
#   staff = [Employee("Tom", 3000), Manager("Lia", 6000, 1000), Intern("Kai", 2000)]
#   print each "<name>: <pay>" and then the total
# Expected output:
#   Tom: 3000
#   Lia: 7000
#   Kai: 1000.0
#   Total: 11000.0
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 6 🟡 Medium - Shape hierarchy and polymorphism
# Base class Shape with area() returning 0 and perimeter() returning 0.
# Rectangle(w, h), Square(side) (inherits from Rectangle!), Circle(r).
# Use math.pi for the circle. Print each shape's name, area and perimeter
# rounded to 2 decimals, then the shape with the largest area.
#   shapes = [Rectangle(3, 4), Square(5), Circle(2)]
# Expected output:
#   Rectangle area=12 perimeter=14
#   Square area=25 perimeter=20
#   Circle area=12.57 perimeter=12.57
#   Largest: Square
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 7 🟡 Medium - Encapsulation
# Class Thermostat with a private attribute __temperature (start 20).
# Methods:
#   get_temp() -> returns the temperature
#   set_temp(value) -> only accepts 10..30 (inclusive), else raise ValueError
#       with message "Temperature must be between 10 and 30"
#   t = Thermostat(); t.set_temp(25); print(t.get_temp())
#   try t.set_temp(50) -> print the error message
#   print(t._Thermostat__temperature)  # show name mangling
# Expected output:
#   25
#   Temperature must be between 10 and 30
#   25
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 8 🟡 Medium - Duck typing
# Create three UNRELATED classes: TextFile, WebPage, Database.
# Each has a read() method returning "text from file", "html from web",
# "rows from db". Write a function load_all(sources) that returns a list
# of read() results. Print the list.
# Expected output:
#   ['text from file', 'html from web', 'rows from db']
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 9 🟡 Medium - MRO
# Create the diamond: A has who() returning "A".
# B(A) and C(A) override who() returning "B" + super().who() and
# "C" + super().who(). D(B, C) returns "D" + super().who().
#   print(D().who())
#   print([cls.__name__ for cls in D.__mro__])
# Expected output:
#   DBCA
#   ['D', 'B', 'C', 'A', 'object']
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 10 🟡 Medium - Composition
# Class Battery(capacity) with method info() -> "<capacity> mAh".
# Class Camera(megapixels) with method info() -> "<megapixels> MP".
# Class Phone(model, battery, camera) that HAS a battery and a camera
# (composition, not inheritance). Method specs() returns
# "<model>: battery <battery info>, camera <camera info>"
#   p = Phone("Pixel", Battery(4500), Camera(50))
#   print(p.specs())
# Expected output:
#   Pixel: battery 4500 mAh, camera 50 MP
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 11 🔴 Hard - Abstract payment system
# Create an abstract class PaymentMethod(ABC) with:
#   abstract method fee(amount) -> the fee for that amount
#   concrete method total(amount) -> amount + fee(amount), rounded to 2
# Children:
#   CreditCard: fee is 2% of amount
#   PayPal:     fee is 3% of amount + 0.30
#   BankTransfer: flat fee of 1.00
# Function checkout(method, amount) prints
#   "<ClassName>: total <total>"
# For amount 100 for all three. Then try creating PaymentMethod() and
# print "Error: " + the TypeError message's first 32 characters.
# Expected output:
#   CreditCard: total 102.0
#   PayPal: total 103.3
#   BankTransfer: total 101.0
#   Error: Can't instantiate abstract class
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 12 🔴 Hard - Mini challenge: Zoo management
# Abstract class Animal(ABC) with:
#   __init__(name, age), abstract method sound(), abstract method food()
#   concrete method describe() -> "<name> (<age>y) says <sound>, eats <food>"
# Children Lion (sound "Roar", food "meat"), Parrot ("Hello!", "seeds"),
# and Snake ("Hiss", "mice").
# Class Zoo (composition!) with:
#   add(animal), feeding_report() returning a dict {food: [names]},
#   oldest() returning the oldest animal's name.
# Expected output (for Leo 5, Polly 12, Sid 3 added in that order):
#   Leo (5y) says Roar, eats meat
#   Polly (12y) says Hello!, eats seeds
#   Sid (3y) says Hiss, eats mice
#   {'meat': ['Leo'], 'seeds': ['Polly'], 'mice': ['Sid']}
#   Oldest: Polly
# ------------------------------------------------------------------
# Your code here


print("exercises.py ran without errors.")
