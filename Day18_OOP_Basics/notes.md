# Day 18 — OOP Part 1: Classes, Objects, `__init__`, Attributes and Methods

**Date:** Friday 18 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Understand **why** we use Object-Oriented Programming (OOP)
- Know the difference between a **class** and an **object**
- Write a class with `__init__` and understand `self`
- Use **instance attributes** and **class attributes** and know the difference
- Write **methods** that read and change an object's data
- Make objects print nicely with `__str__` and `__repr__`
- Build objects that **work together** (BankAccount, Student/Course, ShoppingCart)
- Understand that objects are **mutable** and passed by reference
- See that **everything in Python is an object**

---

## 1. Why OOP?

On Day 14 you stored tasks as dicts and wrote separate functions for them:

```python
account = {"owner": "Ana", "balance": 100}

def deposit(account, amount):
    account["balance"] += amount

deposit(account, 50)
```

This works, but as programs grow:
- The **data** (the dict) and the **actions** (the functions) live in different places.
- Nothing stops someone from writing `account["balanse"] = -999` (typo, invalid value).
- You can't easily see which functions belong to which kind of data.

**OOP** puts data and the actions on that data **together** in one unit: an **object**.

```python
account = BankAccount("Ana", 100)
account.deposit(50)
print(account.balance)    # 150
```

Benefits:
- **Organisation:** everything about bank accounts is in the `BankAccount` class.
- **Reuse:** create as many accounts as you want from one class.
- **Safety:** methods can check rules (no negative deposits).
- **Modelling the real world:** students, courses, carts, products, players…

---

## 2. Class vs object — the blueprint analogy

- A **class** is a **blueprint** (a plan). For example, an architect's plan for a house.
- An **object** (also called an **instance**) is a real thing built from that plan. One plan → many houses.

Every house built from the same plan has the same **structure** (rooms, doors), but each has its
own **data** (colour, owner, address).

| Concept | Analogy | Python |
|---|---|---|
| Class | House blueprint / cookie cutter | `class Dog:` |
| Object / instance | A real house / a cookie | `rex = Dog("Rex")` |
| Attribute | Colour of this house | `rex.name` |
| Method | Something the house can do ("open door") | `rex.bark()` |

### The smallest class

```python
class Dog:
    pass

rex = Dog()           # create an object (call the class like a function)
buddy = Dog()         # another, separate object
print(type(rex))      # <class '__main__.Dog'>
print(rex is buddy)   # False - two different objects
```

**Naming:** classes use `CamelCase` (`BankAccount`, `ShoppingCart`); variables and functions use
`snake_case` (`my_account`, `add_item`).

---

## 3. `__init__` and `self`

`__init__` is a special method that runs **automatically** when you create an object. Its job is to
set up the object's starting data.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name      # store the data ON the object
        self.age = age

rex = Dog("Rex", 3)       # Python calls Dog.__init__(rex, "Rex", 3)
buddy = Dog("Buddy", 5)

print(rex.name, rex.age)      # Rex 3
print(buddy.name, buddy.age)  # Buddy 5
```

### What is `self`?

`self` is **the object itself** — the specific dog being created or used.

- When you write `rex = Dog("Rex", 3)`, inside `__init__`, `self` **is** `rex`.
- `self.name = name` means "store this name on **this** object".
- `self` is always the **first parameter** of a method. You **don't pass it** yourself — Python does.

**Analogy:** When each person fills in a form saying "**my** name is…", the word "my" means a
different person each time. `self` is Python's "my".

(`__init__` is pronounced "dunder init" — **d**ouble **under**score.)

---

## 4. Methods

A **method** is a function defined inside a class. It always takes `self` first, so it can use the
object's data.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says Woof!"

    def have_birthday(self):
        self.age += 1                    # change the object's data
        return f"Happy birthday {self.name}, now {self.age}!"

    def human_years(self):
        return self.age * 7

rex = Dog("Rex", 3)
print(rex.bark())             # Rex says Woof!
print(rex.have_birthday())    # Happy birthday Rex, now 4!
print(rex.human_years())      # 28
```

`rex.bark()` is really `Dog.bark(rex)` — Python passes `rex` as `self` for you.

Methods can take more parameters after `self`, call other methods with `self.method()`, and return
values like any function.

---

## 5. Instance attributes vs class attributes

- **Instance attributes** are set with `self.x = ...` — **each object has its own**.
- **Class attributes** are defined directly in the class body — **shared by all objects**.

```python
class Dog:
    species = "Canis familiaris"   # class attribute: same for every dog
    count = 0                      # shared counter

    def __init__(self, name):
        self.name = name           # instance attribute: different per dog
        Dog.count += 1             # change the SHARED value via the class name

a = Dog("Rex")
b = Dog("Buddy")
print(a.species, b.species)   # Canis familiaris Canis familiaris
print(a.name, b.name)         # Rex Buddy
print(Dog.count)              # 2
```

**Analogy:** In a school, the school name is a **class attribute** (the same for every student);
each student's name is an **instance attribute**.

### ⚠️ The shadowing trap

```python
a.species = "Robot dog"      # creates a NEW instance attribute on a only!
print(a.species)             # Robot dog
print(b.species)             # Canis familiaris   (b still sees the class attribute)
print(Dog.species)           # Canis familiaris
```

To change a class attribute for everyone, assign via the **class**: `Dog.species = "..."`.

### ⚠️ Never use a mutable class attribute for per-object data

```python
class Cart:
    items = []                  # ❌ ONE list shared by ALL carts!
    def add(self, item):
        self.items.append(item)

c1, c2 = Cart(), Cart()
c1.add("apple")
print(c2.items)                 # ['apple']  ← surprise!

class Cart:
    def __init__(self):
        self.items = []         # ✅ each cart gets its own list
```

---

## 6. `__str__` and `__repr__`

By default, printing an object is not helpful:

```python
print(rex)    # <__main__.Dog object at 0x000001F3A2B4C5D0>
```

Add two special methods:

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):                         # for USERS: nice, readable
        return f"{self.name} ({self.age} years old)"

    def __repr__(self):                        # for DEVELOPERS: exact, unambiguous
        return f"Dog(name={self.name!r}, age={self.age})"

rex = Dog("Rex", 3)
print(rex)          # Rex (3 years old)        - print() uses __str__
print(str(rex))     # Rex (3 years old)
print(repr(rex))    # Dog(name='Rex', age=3)   - repr() uses __repr__
print([rex])        # [Dog(name='Rex', age=3)] - lists show items with __repr__
```

| | `__str__` | `__repr__` |
|---|---|---|
| For | End users | Developers, debugging |
| Used by | `print()`, `str()`, f-strings | `repr()`, the REPL, inside lists |
| Goal | Readable | Unambiguous; ideally looks like the code to create the object |

If you write only one, write `__repr__` — Python uses it as a fallback for `__str__` too.
(`!r` in an f-string means "use `repr()`", which adds quotes around strings.)

You'll learn many more "dunder" methods (`__len__`, `__eq__`, `__add__`) on Day 20.

---

## 7. A complete example: BankAccount

```python
class BankAccount:
    bank_name = "PyBank"                 # class attribute

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []                # each account has its own list

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")   # Day 17!
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        self.history.append(("withdraw", amount))

    def __str__(self):
        return f"{self.owner}'s account at {self.bank_name}: ${self.balance:.2f}"

acc = BankAccount("Ana", 100)
acc.deposit(50)
acc.withdraw(30)
print(acc)            # Ana's account at PyBank: $120.00
print(acc.history)    # [('deposit', 50), ('withdraw', 30)]
```

Notice the **methods protect the rules**: you can't deposit `-10`. (On Day 19 you'll learn
encapsulation to stop people changing `balance` directly.)

---

## 8. Objects interacting

Real programs have objects that **use other objects**: an object can be an attribute of another,
or be passed to a method.

### Transfers between accounts

```python
class BankAccount:
    ...
    def transfer(self, amount, other):       # other is another BankAccount
        self.withdraw(amount)
        other.deposit(amount)

ana = BankAccount("Ana", 100)
bob = BankAccount("Bob", 20)
ana.transfer(40, bob)
print(ana.balance, bob.balance)    # 60 60
```

### Student and Course

```python
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = {}               # course title -> grade

    def __repr__(self):
        return f"Student({self.name!r})"

class Course:
    def __init__(self, title, capacity):
        self.title = title
        self.capacity = capacity
        self.students = []             # a list of Student OBJECTS

    def enroll(self, student):
        if len(self.students) >= self.capacity:
            return False
        self.students.append(student)
        return True

    def give_grade(self, student, grade):
        student.grades[self.title] = grade     # change the Student object

python = Course("Python 101", capacity=2)
ana, bob = Student("Ana"), Student("Bob")
python.enroll(ana)
python.enroll(bob)
python.give_grade(ana, 95)
print(python.students)   # [Student('Ana'), Student('Bob')]
print(ana.grades)        # {'Python 101': 95}
```

### Product and ShoppingCart

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__(self):
        self.items = {}                   # Product -> quantity

    def add(self, product, qty=1):
        self.items[product] = self.items.get(product, 0) + qty

    def total(self):
        return sum(p.price * q for p, q in self.items.items())

cart = ShoppingCart()
cart.add(Product("Book", 12.5), 2)
cart.add(Product("Pen", 1.2), 5)
print(cart.total())     # 31.0
```

This is called **composition**: a cart **has** products, a course **has** students.

---

## 9. Objects are mutable (and shared by reference)

Like lists and dicts, your objects can be changed after they are created. And a variable doesn't
contain the object — it's a **name pointing to it**.

```python
a = BankAccount("Ana", 100)
b = a                  # b is the SAME object, not a copy
b.deposit(50)
print(a.balance)       # 150 !
print(a is b)          # True
```

Passing an object to a function also passes **the same object**, so the function can change it:

```python
def add_bonus(account):
    account.deposit(10)

add_bonus(a)
print(a.balance)       # 160
```

Two objects with the same data are still **different** objects:

```python
x = BankAccount("Ana", 100)
y = BankAccount("Ana", 100)
print(x is y)          # False
print(x == y)          # False (by default == compares identity; Day 20 shows how to change this)
```

You can also add attributes to an object at any time (`acc.nickname = "savings"`) — possible, but
it's better to create all attributes in `__init__` so every object has the same shape.

---

## 10. Everything in Python is an object

Numbers, strings, lists, functions, even classes — all are objects with a type, attributes and
methods.

```python
print(type(5))             # <class 'int'>
print((5).bit_length())    # 3     - ints have methods!
print("hi".upper())        # HI    - str is a class, "hi" is an instance
print(type(len))           # <class 'builtin_function_or_method'>

def greet():
    return "hello"
greet.author = "Ana"       # functions are objects: you can even add attributes
print(greet.__name__, greet.author)   # greet Ana

print(type(Dog))           # <class 'type'> - classes are objects too
print(isinstance(rex, Dog))  # True
print(isinstance(5, int))    # True
```

`dir(obj)` lists everything an object has (try `dir("hello")`). This is why `"text".upper()`
and `my_list.append(x)` look exactly like `rex.bark()` — they **are** the same idea. You have been
using objects since Day 1!

---

## ⚠️ Common mistakes

**1. Forgetting `self` in the method definition**
```python
def bark():                 # ❌ TypeError: bark() takes 0 positional arguments but 1 was given
def bark(self):             # ✅
```

**2. Forgetting `self.` when using attributes**
```python
def bark(self):
    return f"{name} says Woof"       # ❌ NameError: name 'name' is not defined
    return f"{self.name} says Woof"  # ✅
```

**3. Forgetting `self.` in `__init__`** — the value is a local variable and disappears:
```python
def __init__(self, name):
    name = name              # ❌ does nothing useful
    self.name = name         # ✅
```

**4. Misspelling `__init__`** — `__int__`, `_init_` or `init` won't run automatically, and you get
`TypeError: Dog() takes no arguments`.

**5. Calling the class without `()` or the method without `()`**
```python
rex = Dog                    # ❌ rex is the class, not an object
print(rex.bark)              # ❌ prints <bound method ...>, doesn't call it
rex = Dog("Rex", 3); print(rex.bark())   # ✅
```

**6. Mutable class attribute shared by all objects** (see section 5).

**7. `__str__` must return a string**
```python
def __str__(self):
    print(self.name)         # ❌ TypeError: __str__ returned non-string (type NoneType)
    return self.name         # ✅
```

---

## 📋 Cheat sheet

```python
class BankAccount:                       # CamelCase name
    bank_name = "PyBank"                 # class attribute (shared)

    def __init__(self, owner, balance=0):  # runs on creation
        self.owner = owner               # instance attributes (per object)
        self.balance = balance

    def deposit(self, amount):           # method: self first
        self.balance += amount
        return self.balance

    def __str__(self):                   # print(obj) / str(obj)
        return f"{self.owner}: {self.balance}"

    def __repr__(self):                  # repr(obj) / REPL / in lists
        return f"BankAccount({self.owner!r}, {self.balance})"

acc = BankAccount("Ana", 100)            # create an object
acc.deposit(50)                          # call a method
acc.balance                              # read an attribute
BankAccount.bank_name                    # class attribute via the class
isinstance(acc, BankAccount)             # True
type(acc).__name__                       # 'BankAccount'
a is b                                   # same object?
dir(acc); vars(acc)                      # explore; vars -> dict of instance attributes
```

---

## 💼 Interview questions

**Q1. What is the difference between a class and an object?**
A class is a blueprint that defines attributes and methods. An object (instance) is a concrete thing
created from the class, with its own data. One class can create many objects.

**Q2. What is `self`?**
A reference to the current object. Python passes it automatically as the first argument when you
call a method on an object (`obj.method()` → `Class.method(obj)`). It lets methods access and change
that object's attributes.

**Q3. What does `__init__` do? Is it a constructor?**
`__init__` initialises a newly created object — it sets its starting attributes. It's commonly called
the constructor, though technically the object is created just before by `__new__`, and `__init__`
only sets it up. It must return `None`.

**Q4. What is the difference between class attributes and instance attributes?**
Class attributes are defined in the class body and shared by all instances. Instance attributes are
set on `self` (usually in `__init__`) and belong to one object. Assigning `obj.attr = x` creates an
instance attribute that hides the class attribute for that object only.

**Q5. What is the difference between `__str__` and `__repr__`?**
`__str__` gives a readable string for end users (`print`, `str`). `__repr__` gives an unambiguous
string for developers (`repr`, REPL, containers), ideally one that looks like valid code to recreate
the object. If `__str__` is missing, `__repr__` is used.

**Q6. What does "everything in Python is an object" mean?**
Every value — ints, strings, functions, modules, classes — is an instance of some class, with a type,
an identity (`id()`), attributes and methods. That's why `"hi".upper()` works and functions can be
stored in lists or passed as arguments.

---

## ✅ Checklist before moving on

- [ ] I can explain class vs object with the blueprint analogy
- [ ] I can write a class with `__init__` and explain `self`
- [ ] I can add methods that read and change attributes
- [ ] I know the difference between class and instance attributes (and the shadowing trap)
- [ ] I never use a mutable class attribute for per-object data
- [ ] I can write `__str__` and `__repr__`
- [ ] I built objects that work together (accounts transferring, a course with students, a cart with products)
- [ ] I understand that `b = a` does not copy an object
- [ ] I can explain "everything in Python is an object"
