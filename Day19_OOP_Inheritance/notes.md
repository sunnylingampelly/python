# Day 19 — OOP Part 2: Inheritance, Polymorphism, Encapsulation, Abstract Classes

**Date:** Saturday 19 Dec 2026 · **Time:** ~2.5–3 hours

## 🎯 Today's goals

By the end of today you will be able to:

- Create a **child class** that reuses code from a **parent class** (inheritance)
- Use `super()` to call the parent's methods
- **Override** a method to change behaviour in a child class
- Understand **multiple inheritance** and the **MRO** (Method Resolution Order), including the "diamond" problem
- Explain **polymorphism** and **duck typing**
- Protect data with **encapsulation** (`_protected` and `__private`)
- Choose between **composition** ("has-a") and **inheritance** ("is-a")
- Write **abstract base classes** with `abc.ABC` and `@abstractmethod`

Yesterday you learned how to build one class. Today you learn how classes **work together**.

---

## 1. What is inheritance?

**Inheritance** lets one class (the **child**, or **subclass**) get all the attributes and methods of another class (the **parent**, or **base class** / **superclass**).

🏠 **Analogy:** A child inherits things from their parents — eye colour, surname, a house. The child does not need to "build" these again. But the child can also have new things (their own phone) and can do some things differently (speak a different language).

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

    def speak(self):
        print(f"{self.name} makes a sound.")


class Dog(Animal):          # Dog inherits from Animal
    def fetch(self):        # a NEW method only dogs have
        print(f"{self.name} fetches the ball!")


rex = Dog("Rex")
rex.eat()      # Rex is eating.          <- came from Animal
rex.speak()    # Rex makes a sound.      <- came from Animal
rex.fetch()    # Rex fetches the ball!   <- Dog's own method
```

The syntax is `class Child(Parent):`.

### Checking relationships

```python
print(isinstance(rex, Dog))      # True
print(isinstance(rex, Animal))   # True   <- a Dog IS an Animal
print(issubclass(Dog, Animal))   # True
print(issubclass(Animal, Dog))   # False  <- not every Animal is a Dog
```

> 💡 Every class in Python secretly inherits from `object`. That is where default methods like `__str__` and `__eq__` come from.

### Why use inheritance?

- **Reuse code:** write common code once in the parent.
- **Organise ideas:** a `Manager` *is an* `Employee`; a `Circle` *is a* `Shape`.
- **Extend behaviour:** add or change only what is different.

---

## 2. `super()` — calling the parent

When the child has its own `__init__`, the parent's `__init__` is **not** run automatically. Use `super()` to call it.

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def describe(self):
        return f"{self.name} earns {self.salary}"


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)   # let the parent set name and salary
        self.language = language         # then add the new attribute


dev = Developer("Ana", 5000, "Python")
print(dev.describe())   # Ana earns 5000
print(dev.language)     # Python
```

🗣️ Read `super().__init__(name, salary)` as: *"Parent, please do your normal setup with these values."*

If you forget `super().__init__(...)`, then `self.name` and `self.salary` are never created, and you get an `AttributeError` later.

---

## 3. Method overriding

**Overriding** = the child defines a method with the **same name** as the parent. Python uses the child's version.

```python
class Animal:
    def speak(self):
        return "..."

class Cat(Animal):
    def speak(self):          # overrides Animal.speak
        return "Meow"

class Cow(Animal):
    def speak(self):
        return "Moo"

print(Cat().speak())   # Meow
print(Cow().speak())   # Moo
```

### Extending instead of replacing

Often you want the parent's behaviour **plus** something extra. Call `super().method()` inside the override:

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def monthly_pay(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def monthly_pay(self):
        base = super().monthly_pay()   # reuse the parent's calculation
        return base + self.bonus


staff = [Employee("Tom", 3000), Manager("Lia", 6000, 1500)]
for person in staff:
    print(person.name, person.monthly_pay())
# Tom 3000
# Lia 7500
```

---

## 4. Multiple inheritance and the MRO

A class can have **more than one parent**: `class C(A, B):`.

```python
class Flyer:
    def fly(self):
        return "I can fly"

class Swimmer:
    def swim(self):
        return "I can swim"

class Duck(Flyer, Swimmer):
    pass

d = Duck()
print(d.fly())    # I can fly
print(d.swim())   # I can swim
```

### The MRO (Method Resolution Order)

If two parents have a method with the same name, which one wins? Python follows the **MRO**: a fixed list of classes it searches, **left to right**, child first.

```python
print(Duck.__mro__)
# (<class '__main__.Duck'>, <class '__main__.Flyer'>, <class '__main__.Swimmer'>, <class 'object'>)
```

### The diamond problem

```
        Base
       /    \
    Left    Right
       \    /
       Bottom
```

```python
class Base:
    def hello(self):
        print("Base")

class Left(Base):
    def hello(self):
        print("Left")
        super().hello()

class Right(Base):
    def hello(self):
        print("Right")
        super().hello()

class Bottom(Left, Right):
    def hello(self):
        print("Bottom")
        super().hello()

Bottom().hello()
# Bottom
# Left
# Right
# Base

print([cls.__name__ for cls in Bottom.__mro__])
# ['Bottom', 'Left', 'Right', 'Base', 'object']
```

🔑 Key point: `super()` does **not** mean "my parent". It means **"the next class in the MRO"**. That is why `Left` calls `Right` (not `Base`), and `Base` runs only **once**. Python calculates the MRO with an algorithm called **C3 linearization**.

> 💡 Advice: multiple inheritance is powerful but can get confusing. Use it mainly for small "mixin" classes that add one feature (like `JsonMixin`, `LogMixin`).

### Mixins

A **mixin** is a small class that adds one ability. It is not meant to be used alone.

```python
import json

class JsonMixin:
    def to_json(self):
        return json.dumps(self.__dict__)

class Product(JsonMixin):
    def __init__(self, name, price):
        self.name = name
        self.price = price

print(Product("Pen", 1.5).to_json())   # {"name": "Pen", "price": 1.5}
```

---

## 5. Polymorphism

**Polymorphism** means "many forms": **the same method call works on different types of objects**, and each object responds in its own way.

📱 **Analogy:** You press "play" on a music app, a video app, or a podcast app. The button is the same, but each app does its own thing.

```python
class Shape:
    def area(self):
        return 0

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14159 * self.r ** 2

shapes = [Rectangle(2, 3), Circle(1)]
for s in shapes:
    print(type(s).__name__, round(s.area(), 2))   # same call, different behaviour
# Rectangle 6
# Circle 3.14
```

The loop does not care what kind of shape it has. It only calls `.area()`. This makes code easy to extend: add a `Triangle` class later and the loop still works without changes.

### Duck typing

> *"If it walks like a duck and quacks like a duck, it is a duck."*

In Python, objects do **not** need a common parent to be used the same way. They only need the **right method**.

```python
class Duck:
    def quack(self):
        return "Quack!"

class Robot:              # NOT related to Duck at all
    def quack(self):
        return "Beep-quack!"

def make_it_quack(thing):
    print(thing.quack())   # we only care that .quack() exists

make_it_quack(Duck())    # Quack!
make_it_quack(Robot())   # Beep-quack!
```

You already use duck typing every day: `len()` works on strings, lists, dicts... anything with a `__len__` method. `for` works on anything iterable.

---

## 6. Encapsulation

**Encapsulation** = keeping an object's data safe inside it, and letting the outside world change it only through methods.

🏦 **Analogy:** You cannot walk into a bank vault and take money. You go to the counter (a method), and the bank checks the rules.

Python has **no truly private** attributes. Instead it uses naming **conventions**:

| Name | Meaning |
|---|---|
| `balance` | public — use freely |
| `_balance` | "protected" — **internal**, please don't touch from outside (just a convention) |
| `__balance` | "private" — Python **renames** it to `_ClassName__balance` (name mangling) |

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner            # public
        self._history = []            # protected (internal use)
        self.__balance = balance      # private (name mangled)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self._history.append(("deposit", amount))

    def get_balance(self):
        return self.__balance


acc = BankAccount("Sam", 100)
acc.deposit(50)
print(acc.get_balance())            # 150
# print(acc.__balance)              # AttributeError!
print(acc._BankAccount__balance)    # 150  <- still reachable; mangling is not security
```

### Why name mangling exists

Its real purpose is to **avoid name clashes in subclasses**. If a child class also uses `self.__balance`, it becomes `_Child__balance` — a different attribute — so the child cannot break the parent by accident.

> 💡 Tomorrow you will learn `@property`, the Pythonic way to control access with getters and setters.

---

## 7. Composition vs inheritance

- **Inheritance = "is-a"**: a `Manager` **is an** `Employee`. A `Circle` **is a** `Shape`.
- **Composition = "has-a"**: a `Car` **has an** `Engine`. A `Library` **has** `Book`s.

With composition, one object **holds another object as an attribute** and uses it.

```python
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
    def start(self):
        return f"Engine ({self.horsepower} hp) started"

class Car:
    def __init__(self, brand, horsepower):
        self.brand = brand
        self.engine = Engine(horsepower)   # Car HAS an Engine

    def start(self):
        return f"{self.brand}: {self.engine.start()}"

print(Car("Toyota", 120).start())
# Toyota: Engine (120 hp) started
```

❌ `class Car(Engine)` would be wrong: a car is **not** an engine.

### Rule of thumb

> **"Favour composition over inheritance."**

- Use inheritance when the "is-a" sentence is truly correct and the child can be used anywhere the parent is used.
- Use composition when you just want to **use** another object's features.
- Deep inheritance trees (5+ levels) are hard to understand. Composition is usually more flexible: you can swap the engine for an `ElectricEngine` without changing `Car`.

---

## 8. Abstract base classes (ABC)

Sometimes a parent class is only a **template**. It says *"every child MUST have these methods"*, but it should never be used by itself. That is an **abstract base class**.

📝 **Analogy:** A job description says "must be able to drive". It is not a person; it is a list of requirements that real people must meet.

```python
from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        """Every payment method must implement this."""

    def receipt(self, amount):          # normal (concrete) method, shared by all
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
# Charging card ending 5678: 25.00
# Paid 25.00 using CreditCard
# PayPal payment from me@mail.com: 25.00
# Paid 25.00 using PayPal
```

What happens if you break the rules?

```python
PaymentMethod()
# TypeError: Can't instantiate abstract class PaymentMethod without an implementation for abstract method 'pay'

class Cash(PaymentMethod):
    pass          # forgot to write pay()

Cash()
# TypeError: Can't instantiate abstract class Cash without an implementation for abstract method 'pay'
```

✅ The error happens when you **create** the object — early, and with a clear message. That is the main benefit of ABCs.

You can also make abstract **properties** by stacking `@property` and `@abstractmethod`.

---

## 9. Putting it all together — payroll example

```python
from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name, emp_id):
        self.name = name
        self._emp_id = emp_id

    @abstractmethod
    def monthly_pay(self):
        ...

    def __str__(self):
        return f"{type(self).__name__}({self.name}) -> {self.monthly_pay():.2f}"


class Developer(Employee):
    def __init__(self, name, emp_id, salary):
        super().__init__(name, emp_id)
        self.salary = salary
    def monthly_pay(self):
        return self.salary


class Manager(Developer):
    def __init__(self, name, emp_id, salary, bonus):
        super().__init__(name, emp_id, salary)
        self.bonus = bonus
    def monthly_pay(self):
        return super().monthly_pay() + self.bonus


class Contractor(Employee):
    def __init__(self, name, emp_id, hours, rate):
        super().__init__(name, emp_id)
        self.hours, self.rate = hours, rate
    def monthly_pay(self):
        return self.hours * self.rate


team = [Developer("Ana", 1, 5000), Manager("Lia", 2, 6000, 1500), Contractor("Bob", 3, 80, 40)]
for e in team:
    print(e)
print("Total:", sum(e.monthly_pay() for e in team))
# Developer(Ana) -> 5000.00
# Manager(Lia) -> 7500.00
# Contractor(Bob) -> 3200.00
# Total: 15700
```

This example uses inheritance, `super()`, overriding, abstraction, encapsulation (`_emp_id`) and polymorphism (`e.monthly_pay()` in a loop).

---

## ⚠️ Common mistakes

**1. Forgetting to call `super().__init__()`**
```python
# ❌ Wrong
class Dev(Employee):
    def __init__(self, name, salary, lang):
        self.lang = lang                # name and salary never set!

# ✅ Right
class Dev(Employee):
    def __init__(self, name, salary, lang):
        super().__init__(name, salary)
        self.lang = lang
```

**2. Calling the parent with the class name in multiple inheritance**
```python
# ❌ Can run Base.__init__ twice in a diamond
class Left(Base):
    def __init__(self):
        Base.__init__(self)

# ✅ Use super(), it follows the MRO
class Left(Base):
    def __init__(self):
        super().__init__()
```

**3. Using inheritance for "has-a"**
```python
# ❌ A Library is not a list of books
class Library(list): ...

# ✅ A Library HAS a list of books
class Library:
    def __init__(self):
        self.books = []
```

**4. Thinking `__private` is secure** — it is only renamed (`_Class__attr`). Anyone can still read it. It is a tool to avoid accidents, not a lock.

**5. Misspelling an overridden method name**
```python
# ❌ 'are' instead of 'area' — the parent's area() still runs, no error!
class Square(Shape):
    def are(self): ...
```

**6. Forgetting `ABC` as the parent** — `@abstractmethod` has no effect unless the class inherits from `ABC`.

**7. Checking types instead of using polymorphism**
```python
# ❌ Long if/elif chain — must be edited for every new shape
if isinstance(s, Circle): ...
elif isinstance(s, Rectangle): ...

# ✅ Let each class do its own job
s.area()
```

---

## 📋 Cheat sheet

```python
class Child(Parent):                     # inheritance
    def __init__(self, a, b):
        super().__init__(a)              # call parent's __init__
        self.b = b

    def method(self):                    # override
        result = super().method()        # extend parent's version
        return result + 1

class C(A, B): ...                       # multiple inheritance
C.__mro__  /  C.mro()                    # method resolution order

isinstance(obj, Parent)                  # True for children too
issubclass(Child, Parent)                # True

self.public      self._protected      self.__private   # -> _Class__private

from abc import ABC, abstractmethod
class Base(ABC):
    @abstractmethod
    def must_have(self): ...             # children MUST implement this
```

| Concept | One-line summary |
|---|---|
| Inheritance | Child reuses parent's code ("is-a") |
| `super()` | Call the **next** class in the MRO |
| Overriding | Same method name in child replaces parent's |
| MRO | Search order: child → parents left to right → object |
| Polymorphism | Same call, different behaviour per class |
| Duck typing | Only the methods matter, not the type |
| Encapsulation | Hide internal data, expose methods |
| Composition | Object holds another object ("has-a") |
| ABC | Template class that cannot be created; forces methods |

---

## 💼 Interview questions

**Q1. What is the difference between inheritance and composition? When do you use each?**
A: Inheritance models an "is-a" relationship (a `Manager` is an `Employee`); the child gets all the parent's code. Composition models "has-a" (a `Car` has an `Engine`); one object holds another as an attribute. Prefer composition when in doubt, because it is more flexible and creates less tight coupling.

**Q2. What does `super()` do?**
A: It returns a proxy to the **next class in the MRO**, so you can call methods of the parent (or the next class in a multiple-inheritance chain). It is most often used as `super().__init__(...)` to reuse the parent's setup.

**Q3. What is the MRO and how does Python solve the diamond problem?**
A: The Method Resolution Order is the order in which Python searches classes for a method. Python uses C3 linearization: child first, then parents left to right, and each class appears only once, before its own parents. You can see it with `ClassName.__mro__`. Because each class appears once, the shared base in a diamond runs only once when everyone uses `super()`.

**Q4. What is polymorphism? Give an example.**
A: The same interface works for different types. Example: `for s in shapes: s.area()` — each shape class calculates its area differently. Built-in example: `len()` works for strings, lists and dicts.

**Q5. What is duck typing?**
A: Python cares about what an object **can do** (its methods), not what type it is. If an object has a `.read()` method, you can use it like a file, even if it is not a real file.

**Q6. Does Python have private variables?**
A: Not truly. `_name` is a convention meaning "internal". `__name` triggers name mangling (renamed to `_ClassName__name`), which avoids accidental clashes in subclasses, but it can still be accessed.

**Q7. What is an abstract class and why use one?**
A: A class that inherits from `abc.ABC` and has at least one `@abstractmethod`. It cannot be instantiated. Subclasses must implement all abstract methods, otherwise creating them raises `TypeError`. It defines a clear contract/interface for a family of classes.

**Q8. What is method overriding vs method overloading?**
A: Overriding = a child redefines a parent's method with the same name. Overloading = several methods with the same name but different parameters; Python does **not** support classic overloading (the last definition wins), you use default arguments or `*args` instead.

---

## ✅ Checklist before moving on

- [ ] I can write `class Child(Parent):` and use `super().__init__()`
- [ ] I can override a method and also extend it with `super().method()`
- [ ] I can print `__mro__` and explain the order in a diamond
- [ ] I can explain polymorphism and duck typing with my own example
- [ ] I know the difference between `_x` and `__x` and what name mangling does
- [ ] I can decide between "is-a" (inheritance) and "has-a" (composition)
- [ ] I can write an abstract class with `ABC` and `@abstractmethod`, and I know what error appears if a child forgets a method
- [ ] I finished `exercises.py` before opening `solutions.py`
