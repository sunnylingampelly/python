"""
Day 18 - OOP Part 1: classes, objects, __init__, attributes, methods
Run: python examples.py
"""

print("\n=== 1. Why OOP: dict + functions vs an object ===")
# Old way (Day 14 style): data and functions are separate
account_dict = {"owner": "Ana", "balance": 100}


def deposit_dict(account, amount):
    account["balance"] += amount


deposit_dict(account_dict, 50)
print("Dict version:", account_dict)


# OOP way: data and actions together
class SimpleAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount


acc = SimpleAccount("Ana", 100)
acc.deposit(50)
print("Object version:", acc.owner, acc.balance)

print("\n=== 2. The smallest class: class vs object ===")


class Empty:
    pass


first = Empty()        # create objects by calling the class
second = Empty()
print("Type:", type(first).__name__)
print("Same object?", first is second)
print("Both are Empty?", isinstance(first, Empty), isinstance(second, Empty))

print("\n=== 3. __init__ and self ===")


class Dog:
    def __init__(self, name, age):
        print(f"  __init__ running for {name}")
        self.name = name        # instance attribute
        self.age = age


rex = Dog("Rex", 3)            # Python calls Dog.__init__(rex, "Rex", 3)
buddy = Dog("Buddy", 5)
print(rex.name, rex.age, "|", buddy.name, buddy.age)
print("vars(rex):", vars(rex))  # the object's own attributes as a dict

print("\n=== 4. Methods ===")


class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says Woof!"

    def have_birthday(self):
        self.age += 1            # change the object's data
        return f"Happy birthday {self.name}, now {self.age}!"

    def human_years(self):
        return self.age * 7

    def describe(self):
        # a method can call other methods through self
        return f"{self.bark()} I am {self.human_years()} in human years."


rex = Dog("Rex", 3)
print(rex.bark())
print(rex.have_birthday())
print(rex.describe())
print("Same call written the long way:", Dog.bark(rex))

print("\n=== 5. Class attributes vs instance attributes ===")


class Student:
    school = "Python Academy"   # class attribute: shared
    count = 0                   # shared counter

    def __init__(self, name):
        self.name = name        # instance attribute: one per object
        Student.count += 1      # change the shared value via the class


a = Student("Ana")
b = Student("Bob")
print("Names:", a.name, b.name)
print("Schools:", a.school, "|", b.school)
print("Student.count:", Student.count)

Student.school = "PyUniversity"           # change for everyone
print("After changing the class attribute:", a.school, "|", b.school)

a.school = "Home School"                  # creates an INSTANCE attribute on a only
print("After a.school = ...:", a.school, "|", b.school, "|", Student.school)
print("vars(a):", vars(a), "| vars(b):", vars(b))

print("\n=== 6. The mutable class attribute trap ===")


class BadCart:
    items = []                  # ONE list shared by all carts!

    def add(self, item):
        self.items.append(item)


class GoodCart:
    def __init__(self):
        self.items = []         # each cart gets its own list

    def add(self, item):
        self.items.append(item)


bad1, bad2 = BadCart(), BadCart()
bad1.add("apple")
print("BadCart  - cart 2 items:", bad2.items, "<- surprise!")
good1, good2 = GoodCart(), GoodCart()
good1.add("apple")
print("GoodCart - cart 2 items:", good2.items)

print("\n=== 7. __str__ and __repr__ ===")


class PlainDog:
    def __init__(self, name):
        self.name = name


default_text = str(PlainDog("Rex"))       # e.g. <__main__.PlainDog object at 0x01AB...>
print("Without __str__:", default_text.split(" at ")[0] + " at 0x...>  (the address changes)")


class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age} years old)"

    def __repr__(self):
        return f"Dog(name={self.name!r}, age={self.age})"


rex = Dog("Rex", 3)
print("print(rex):  ", rex)
print("str(rex):    ", str(rex))
print("repr(rex):   ", repr(rex))
print("f-string:    ", f"My dog is {rex}")
print("In a list:   ", [rex, Dog("Max", 1)])

print("\n=== 8. A complete class: BankAccount ===")


class BankAccount:
    bank_name = "PyBank"

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.balance:
            raise ValueError(f"Insufficient funds: balance is {self.balance}")
        self.balance -= amount
        self.history.append(("withdraw", amount))

    def transfer(self, amount, other):
        """Move money from this account to another BankAccount object."""
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(("transfer out", amount, other.owner))

    def __str__(self):
        return f"{self.owner}'s account at {self.bank_name}: ${self.balance:.2f}"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"


ana = BankAccount("Ana", 100)
ana.deposit(50)
ana.withdraw(30)
print(ana)
print("History:", ana.history)
for bad_amount in [-10, 1000]:
    try:
        ana.withdraw(bad_amount)
    except ValueError as error:
        print("Refused:", error)

print("\n=== 9. Objects interacting: transfer ===")
bob = BankAccount("Bob", 20)
print("Before:", repr(ana), repr(bob))
ana.transfer(40, bob)
print("After: ", repr(ana), repr(bob))

print("\n=== 10. Objects interacting: Student and Course ===")


class Learner:
    def __init__(self, name):
        self.name = name
        self.grades = {}              # course title -> grade

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)

    def __repr__(self):
        return f"Learner({self.name!r})"


class Course:
    def __init__(self, title, capacity):
        self.title = title
        self.capacity = capacity
        self.students = []            # list of Learner OBJECTS

    def enroll(self, learner):
        if len(self.students) >= self.capacity:
            print(f"  {self.title} is full, {learner.name} not enrolled")
            return False
        self.students.append(learner)
        return True

    def give_grade(self, learner, grade):
        learner.grades[self.title] = grade    # change the other object

    def __str__(self):
        return f"{self.title} ({len(self.students)}/{self.capacity} students)"


python_course = Course("Python 101", capacity=2)
sql_course = Course("SQL Basics", capacity=5)
ana_s, bob_s, chen_s = Learner("Ana"), Learner("Bob"), Learner("Chen")
for learner in [ana_s, bob_s, chen_s]:
    python_course.enroll(learner)
sql_course.enroll(ana_s)
python_course.give_grade(ana_s, 95)
python_course.give_grade(bob_s, 78)
sql_course.give_grade(ana_s, 85)
print(python_course, "->", python_course.students)
print(sql_course, "->", sql_course.students)
print("Ana's grades:", ana_s.grades, "| average:", ana_s.average())

print("\n=== 11. Objects interacting: Product and ShoppingCart ===")


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"Product({self.name!r}, {self.price})"


class ShoppingCart:
    def __init__(self):
        self.items = {}                     # Product -> quantity

    def add(self, product, qty=1):
        self.items[product] = self.items.get(product, 0) + qty

    def remove(self, product):
        self.items.pop(product, None)

    def total(self):
        return sum(p.price * q for p, q in self.items.items())

    def receipt(self):
        lines = [f"  {p.name:<8} x{q}  {p.price * q:>7.2f}" for p, q in self.items.items()]
        lines.append(f"  {'TOTAL':<11} {self.total():>7.2f}")
        return "\n".join(lines)


book = Product("Book", 12.5)
pen = Product("Pen", 1.2)
mug = Product("Mug", 8.0)
cart = ShoppingCart()
cart.add(book, 2)
cart.add(pen, 5)
cart.add(mug)
cart.add(pen)          # adds to the existing quantity
cart.remove(mug)
print(cart.receipt())

print("\n=== 12. Objects are mutable and shared by reference ===")
x = BankAccount("Xia", 100)
y = x                       # NOT a copy - same object
y.deposit(50)
print("x.balance after y.deposit:", x.balance, "| x is y:", x is y)


def add_bonus(account):
    account.deposit(10)     # changes the object the caller passed in


add_bonus(x)
print("After add_bonus(x):", x.balance)

twin1 = BankAccount("Twin", 100)
twin2 = BankAccount("Twin", 100)
print("Same data, same object?", twin1 is twin2, "| equal with ==?", twin1 == twin2)
print("Different ids:", id(twin1) != id(twin2))

print("\n=== 13. Everything is an object ===")
print("type(5):", type(5).__name__, "| (5).bit_length():", (5).bit_length())
print('"hi".upper():', "hi".upper(), "| type:", type("hi").__name__)


def greet():
    return "hello"


greet.author = "Ana"                     # functions can have attributes
print("Function name and attribute:", greet.__name__, greet.author)
print("type(Dog):", type(Dog).__name__)  # classes are objects of type 'type'
print("isinstance(rex, Dog):", isinstance(rex, Dog))
print("isinstance(True, int):", isinstance(True, int))
print("Some str methods:", [m for m in dir("text") if not m.startswith("_")][:6])

print("\nAll examples finished.")
