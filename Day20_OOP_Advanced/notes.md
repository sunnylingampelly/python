# Day 20 — OOP Part 3: Dunder Methods, @property, Class/Static Methods, Dataclasses

**Date:** Sunday 20 Dec 2026 · **Time:** ~2.5–3 hours

## 🎯 Today's goals

By the end of today you will be able to:

- Make your objects work with Python's built-in features (`len()`, `==`, `<`, `+`, `[]`, `in`, `for`, `if`) using **dunder methods**
- **Overload operators** for your own types (`Vector`, `Money`)
- Use `@property` for clean getters, setters and **validation**
- Write **alternative constructors** with `@classmethod`, and helper functions with `@staticmethod`
- Avoid the classic **class variable vs instance variable** trap
- Write short, powerful classes with `@dataclass`
- Know what `__slots__` is for
- Use `Enum` for fixed sets of named values

---

## 1. Dunder (magic) methods — the big idea

"Dunder" = **d**ouble **under**score: `__len__`, `__add__`, `__eq__`...

You never call them directly. **Python calls them for you** when you use built-in syntax:

| You write | Python calls |
|---|---|
| `str(obj)`, `print(obj)` | `obj.__str__()` |
| `repr(obj)`, REPL display | `obj.__repr__()` |
| `len(obj)` | `obj.__len__()` |
| `a == b` | `a.__eq__(b)` |
| `a < b` | `a.__lt__(b)` |
| `a + b` | `a.__add__(b)` |
| `obj[key]` | `obj.__getitem__(key)` |
| `x in obj` | `obj.__contains__(x)` |
| `for x in obj` | `obj.__iter__()` |
| `obj()` | `obj.__call__()` |
| `if obj:` / `bool(obj)` | `obj.__bool__()` (or `__len__`) |

🔌 **Analogy:** Dunder methods are like **standard plugs**. If your device has the right plug, it works in every socket in the house. If your class has `__len__`, it works with `len()` — just like a list.

### `__str__` vs `__repr__` (recap)

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __str__(self):                    # for humans
        return f"({self.x}, {self.y})"
    def __repr__(self):                   # for developers, ideally looks like code
        return f"Point(x={self.x}, y={self.y})"

p = Point(1, 2)
print(p)          # (1, 2)
print(repr(p))    # Point(x=1, y=2)
print([p])        # [Point(x=1, y=2)]   <- lists use repr for their items
```

> 💡 If you write only one, write `__repr__`. `print()` falls back to `__repr__` when there is no `__str__`.

### Container-like objects: `__len__`, `__getitem__`, `__contains__`, `__iter__`

```python
class Playlist:
    def __init__(self, name, songs):
        self.name = name
        self.songs = list(songs)

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        return self.songs[index]       # supports ints AND slices for free

    def __contains__(self, song):
        return song in self.songs

    def __iter__(self):
        return iter(self.songs)

pl = Playlist("Chill", ["Song A", "Song B", "Song C"])
print(len(pl))            # 3
print(pl[0])              # Song A
print(pl[-1])             # Song C
print(pl[0:2])            # ['Song A', 'Song B']
print("Song B" in pl)     # True
for s in pl:
    print(s, end=" | ")   # Song A | Song B | Song C |
```

### `__bool__` — truthiness

```python
class Cart:
    def __init__(self):
        self.items = []
    def __bool__(self):
        return len(self.items) > 0

cart = Cart()
if not cart:
    print("Cart is empty")    # Cart is empty
```

Without `__bool__`, Python tries `__len__` (0 → False). Without both, every object is `True`.

### `__call__` — objects you can call like functions

```python
class Multiplier:
    def __init__(self, factor):
        self.factor = factor
    def __call__(self, x):
        return x * self.factor

double = Multiplier(2)
print(double(10))         # 20   <- the object acts like a function
print(callable(double))   # True
```

---

## 2. Comparison: `__eq__` and `__lt__`

By default `==` checks **identity** (is it the same object in memory?):

```python
class Book:
    def __init__(self, title, pages):
        self.title, self.pages = title, pages

print(Book("Dune", 600) == Book("Dune", 600))   # False  (two different objects)
```

Add `__eq__` to compare by **value**:

```python
class Book:
    def __init__(self, title, pages):
        self.title, self.pages = title, pages

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented          # let Python try other options
        return (self.title, self.pages) == (other.title, other.pages)

    def __lt__(self, other):               # enables < and sorting
        if not isinstance(other, Book):
            return NotImplemented
        return self.pages < other.pages

    def __repr__(self):
        return f"Book({self.title!r}, {self.pages})"

books = [Book("Dune", 600), Book("Hobbit", 300), Book("Emma", 450)]
print(Book("Dune", 600) == Book("Dune", 600))   # True
print(sorted(books))
# [Book('Hobbit', 300), Book('Emma', 450), Book('Dune', 600)]
print(min(books))                               # Book('Hobbit', 300)
```

> 💡 `NotImplemented` (not `NotImplementedError`!) is a special value that means "I don't know how to compare with this type". Python then tries the other side or returns `False` for `==`.

> ⚠️ If you define `__eq__`, Python sets `__hash__` to `None`, so the object can no longer be a dict key or set item. If you need that, also define `__hash__` (or use a frozen dataclass, see below).

---

## 3. Operator overloading: `Vector` and `Money`

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):          # v1 + v2
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):          # v1 - v2
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):         # v * 3
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):        # 3 * v  (r = "right side")
        return self * scalar

    def __abs__(self):                 # abs(v) -> length
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __eq__(self, other):
        return isinstance(other, Vector) and (self.x, self.y) == (other.x, other.y)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

a, b = Vector(1, 2), Vector(3, 4)
print(a + b)       # Vector(4, 6)
print(b - a)       # Vector(2, 2)
print(a * 3)       # Vector(3, 6)
print(3 * a)       # Vector(3, 6)   <- needs __rmul__
print(abs(b))      # 5.0
```

### Money — operator overloading with rules

```python
class Money:
    def __init__(self, amount, currency="EUR"):
        self.amount = round(amount, 2)
        self.currency = currency

    def __add__(self, other):
        if isinstance(other, Money):
            if other.currency != self.currency:
                raise ValueError("Cannot add different currencies")
            return Money(self.amount + other.amount, self.currency)
        return NotImplemented

    def __radd__(self, other):          # makes sum() work (sum starts with 0)
        if other == 0:
            return self
        return self.__add__(other)

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"

prices = [Money(9.99), Money(5.01), Money(10)]
print(sum(prices))                 # 25.00 EUR
print(Money(5) + Money(2.5))       # 7.50 EUR
```

> 💡 Real money code should use `decimal.Decimal` instead of `float` to avoid rounding errors. We keep floats here to focus on the OOP idea.

Other operators you can overload: `__truediv__` (`/`), `__floordiv__` (`//`), `__mod__` (`%`), `__neg__` (`-x`), `__le__`, `__gt__`, `__ge__`, `__ne__`, `__iadd__` (`+=`).

---

## 4. `@property` — smart attributes

Yesterday you used `get_balance()` and `set_temp()` methods. Python has a nicer way: **properties**. They look like normal attributes from the outside, but run code inside.

🚪 **Analogy:** A property is like a hotel receptionist. Guests just say "room 12, please" (simple), but the receptionist checks things behind the desk (validation).

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age          # this ALREADY uses the setter below!

    @property
    def age(self):              # getter
        return self._age

    @age.setter
    def age(self, value):       # setter with validation
        if not isinstance(value, int) or value < 0:
            raise ValueError("Age must be a non-negative integer")
        self._age = value

p = Person("Ana", 30)
print(p.age)       # 30      <- no parentheses!
p.age = 31         # calls the setter
print(p.age)       # 31
try:
    p.age = -5
except ValueError as e:
    print(e)       # Age must be a non-negative integer
```

Notice: the real data lives in `self._age`. The property is named `age`.

### Read-only and computed properties

```python
class Rectangle:
    def __init__(self, w, h):
        self.w, self.h = w, h

    @property
    def area(self):             # computed every time, always up to date
        return self.w * self.h

r = Rectangle(2, 3)
print(r.area)     # 6
r.w = 10
print(r.area)     # 30
# r.area = 5      # AttributeError: property 'area' of 'Rectangle' object has no setter
```

### Why properties are great

Start with a plain attribute (`self.age = age`). If you later need validation, change it to a property — **code that uses `obj.age` does not need to change**. That is why Python programmers don't write `get_x()`/`set_x()` everywhere like Java.

---

## 5. `@classmethod` and `@staticmethod`

| Kind | First parameter | Can access | Typical use |
|---|---|---|---|
| Instance method | `self` (the object) | object + class | normal behaviour |
| `@classmethod` | `cls` (the class) | class only | **alternative constructors**, factory methods |
| `@staticmethod` | nothing | nothing automatic | helper function that belongs logically in the class |

```python
from datetime import date

class Person:
    def __init__(self, name, birth_year):
        self.name = name
        self.birth_year = birth_year

    @classmethod
    def from_string(cls, text):            # "Ana-1995"
        name, year = text.split("-")
        return cls(name, int(year))        # cls() == Person(), but also works for subclasses

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["birth_year"])

    @staticmethod
    def is_adult_year(birth_year):         # no self, no cls
        return date.today().year - birth_year >= 18

    def __repr__(self):
        return f"Person({self.name!r}, {self.birth_year})"

print(Person.from_string("Ana-1995"))                       # Person('Ana', 1995)
print(Person.from_dict({"name": "Bo", "birth_year": 2001})) # Person('Bo', 2001)
print(Person.is_adult_year(2015))                           # False
```

You already used built-in alternative constructors: `dict.fromkeys(...)`, `datetime.fromisoformat(...)`, `int.from_bytes(...)`.

> 💡 Use `cls(...)`, not `Person(...)`, inside a classmethod. Then `Student.from_string(...)` correctly builds a `Student`.

---

## 6. Class variables vs instance variables

- **Class variable:** defined in the class body, **shared by all objects**.
- **Instance variable:** defined with `self.x = ...`, **belongs to one object**.

```python
class Dog:
    species = "Canis familiaris"   # class variable (shared)
    count = 0

    def __init__(self, name):
        self.name = name           # instance variable (per object)
        Dog.count += 1             # update the CLASS variable

a, b = Dog("Rex"), Dog("Max")
print(a.species, b.species)   # Canis familiaris Canis familiaris
print(Dog.count)              # 2
```

### ⚠️ Pitfall 1: mutable class variable

```python
class Student:
    grades = []                    # ❌ ONE list shared by ALL students!
    def __init__(self, name):
        self.name = name
    def add_grade(self, g):
        self.grades.append(g)

s1, s2 = Student("A"), Student("B")
s1.add_grade(90)
print(s2.grades)    # [90]   <- s2 got s1's grade! Bug!
```

✅ Fix: create the list in `__init__`: `self.grades = []`.

### ⚠️ Pitfall 2: assigning through `self` creates a NEW instance variable

```python
class Counter:
    count = 0
    def increment(self):
        self.count += 1     # creates self.count on THIS object, class stays 0

c = Counter()
c.increment()
print(c.count, Counter.count)   # 1 0
```

✅ To change the shared value, write `Counter.count += 1` (or `type(self).count += 1`).

---

## 7. `@dataclass` — less typing, more features

Many classes just **hold data**. Writing `__init__`, `__repr__`, `__eq__` again and again is boring. `@dataclass` writes them for you.

```python
from dataclasses import dataclass, field

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0                   # default value

p = Product("Pen", 1.5, 10)
print(p)                                # Product(name='Pen', price=1.5, quantity=10)
print(p == Product("Pen", 1.5, 10))     # True   <- __eq__ for free
```

The type hints (`name: str`) are **required** — that's how the dataclass knows which fields exist. (Python does not check the types at runtime.)

### Mutable defaults: `field(default_factory=...)`

```python
@dataclass
class Order:
    customer: str
    items: list[str] = field(default_factory=list)   # ✅ new list per object
    # items: list[str] = []                          # ❌ ValueError: mutable default not allowed

o = Order("Ana")
o.items.append("Pen")
print(o)        # Order(customer='Ana', items=['Pen'])
```

### `__post_init__` — validation after the auto `__init__`

```python
@dataclass
class Temperature:
    celsius: float
    def __post_init__(self):
        if self.celsius < -273.15:
            raise ValueError("Below absolute zero!")
```

### `frozen=True` (immutable) and `order=True` (sortable)

```python
@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int
    patch: int = 0

v1, v2 = Version(1, 4), Version(1, 10, 2)
print(v1 < v2)                   # True   (compares fields in order: major, minor, patch)
print(sorted([v2, v1]))          # [Version(major=1, minor=4, patch=0), Version(major=1, minor=10, patch=2)]
print({v1: "old"})               # frozen dataclasses are hashable -> can be dict keys
# v1.major = 2                   # dataclasses.FrozenInstanceError: cannot assign to field 'major'
```

Other useful bits: `field(repr=False)` hides a field from repr, `field(compare=False)` ignores it in `==`, `dataclasses.asdict(obj)` turns it into a dict (great for JSON!).

```python
from dataclasses import asdict
print(asdict(Product("Pen", 1.5, 10)))   # {'name': 'Pen', 'price': 1.5, 'quantity': 10}
```

---

## 8. `__slots__` (brief)

Normally each object stores its attributes in a dictionary (`obj.__dict__`). That is flexible but uses memory. `__slots__` fixes the list of allowed attributes:

```python
class Pixel:
    __slots__ = ("x", "y", "color")
    def __init__(self, x, y, color):
        self.x, self.y, self.color = x, y, color

px = Pixel(1, 2, "red")
# px.size = 5     # AttributeError: 'Pixel' object has no attribute 'size' and no __dict__ ...
```

✅ Less memory (useful with **millions** of objects), slightly faster, and protects from typos.
❌ Less flexible. Don't use it by default. With dataclasses: `@dataclass(slots=True)`.

---

## 9. `Enum` — a fixed set of named values

Use an Enum instead of "magic strings" like `"red"` or numbers like `2`.

```python
from enum import Enum, auto

class Status(Enum):
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"

class Color(Enum):
    RED = auto()     # auto() picks the values 1, 2, 3...
    GREEN = auto()
    BLUE = auto()

s = Status.SHIPPED
print(s)                     # Status.SHIPPED
print(s.name, s.value)       # SHIPPED shipped
print(Status("delivered"))   # Status.DELIVERED   <- look up by value
print(Status["PENDING"])     # Status.PENDING     <- look up by name
print(s == Status.SHIPPED)   # True
print([c.name for c in Color])   # ['RED', 'GREEN', 'BLUE']
```

Why? Typos are caught immediately (`Status.SHIPED` → `AttributeError`), your editor can autocomplete, and the list of allowed values is in one place. Enums also work nicely with `match`:

```python
match s:
    case Status.PENDING:
        print("Waiting")
    case Status.SHIPPED:
        print("On the way")    # On the way
```

---

## ⚠️ Common mistakes

**1. Calling dunder methods directly**
```python
# ❌ len works, but it's not the Pythonic way
pl.__len__()
# ✅
len(pl)
```

**2. Property and attribute with the same name → infinite recursion**
```python
# ❌ RecursionError: the setter calls itself forever
@age.setter
def age(self, value):
    self.age = value
# ✅ store in a different (underscore) name
@age.setter
def age(self, value):
    self._age = value
```

**3. Calling a property with parentheses** — `p.age()` → `TypeError: 'int' object is not callable`. Use `p.age`.

**4. Mutable class variables** (`grades = []` in the class body) — shared by all objects. Put it in `__init__`.

**5. Mutable default in a dataclass** — `items: list = []` raises `ValueError`. Use `field(default_factory=list)`.

**6. Returning `None` from `__add__`** — always **return a new object**. Don't modify `self` in `__add__` (that's what `__iadd__` is for).

**7. Forgetting `__rmul__`/`__radd__`** — `3 * v` and `sum(moneys)` fail without them.

**8. Using `Person(...)` instead of `cls(...)` in a classmethod** — subclasses then get the wrong type.

**9. Comparing an Enum to its raw value** — `Status.SHIPPED == "shipped"` is `False`. Compare to `Status.SHIPPED`, or use `.value`.

---

## 📋 Cheat sheet

```python
# Dunder methods
__str__  __repr__  __len__  __eq__  __lt__  __add__  __radd__  __sub__  __mul__  __rmul__
__getitem__  __contains__  __iter__  __call__  __bool__  __abs__  __hash__
return NotImplemented          # "I can't handle this type"

# Property
@property
def x(self): return self._x
@x.setter
def x(self, value): ...validate...; self._x = value

# Class & static methods
@classmethod
def from_string(cls, s): return cls(...)
@staticmethod
def helper(a, b): ...

# Dataclasses
from dataclasses import dataclass, field, asdict
@dataclass(frozen=False, order=False, slots=False)
class C:
    a: int
    b: list[str] = field(default_factory=list)
    def __post_init__(self): ...

# Enum
from enum import Enum, auto
class Color(Enum):
    RED = auto()
Color.RED.name, Color.RED.value, Color["RED"], Color(1)
```

| Need | Use |
|---|---|
| Nice printing | `__repr__` / `__str__` |
| Compare by value | `__eq__` (or dataclass) |
| Sorting | `__lt__` (or `order=True`) |
| `+ - *` on your type | `__add__`, `__sub__`, `__mul__` |
| Validation on assignment | `@property` + setter |
| Another way to build objects | `@classmethod` |
| Utility function inside class | `@staticmethod` |
| Data-holding class | `@dataclass` |
| Fixed set of choices | `Enum` |

---

## 💼 Interview questions

**Q1. What are dunder (magic) methods?**
A: Special methods with double underscores, like `__init__`, `__len__`, `__add__`. Python calls them automatically for built-in operations (`len(x)`, `x + y`, `x[0]`), so your own classes can behave like built-in types.

**Q2. What is the difference between `__str__` and `__repr__`?**
A: `__str__` gives a readable string for end users (used by `print`). `__repr__` gives an unambiguous string for developers, ideally valid Python code that recreates the object (used in the REPL, in lists, and as a fallback for `str`).

**Q3. What is the difference between `@classmethod` and `@staticmethod`?**
A: A classmethod receives the class (`cls`) as the first argument and is mostly used for alternative constructors/factories that also work for subclasses. A staticmethod receives nothing automatically; it's a normal function placed inside the class for organisation.

**Q4. Why use `@property` instead of getter/setter methods?**
A: It keeps the simple attribute syntax (`obj.age = 5`) while allowing validation or computed values. You can start with a plain attribute and switch to a property later without breaking any code that uses the class.

**Q5. What does `@dataclass` generate? What do `frozen` and `order` do?**
A: It generates `__init__`, `__repr__` and `__eq__` from the annotated fields. `frozen=True` makes instances immutable (and hashable). `order=True` adds `<`, `<=`, `>`, `>=` comparing fields as a tuple in definition order.

**Q6. What is the difference between a class variable and an instance variable? What is a common bug?**
A: A class variable is shared by all instances; an instance variable belongs to one object. The common bug is a mutable class variable (like a list) that all instances accidentally share and modify.

**Q7. What is `__slots__` and when would you use it?**
A: It declares a fixed set of attributes and removes the per-object `__dict__`. It saves memory and speeds up attribute access; useful when creating a very large number of small objects.

**Q8. Why would you use an Enum?**
A: To represent a fixed set of named constants. It prevents typos and invalid values, makes code more readable than magic strings/numbers, and groups related constants together.

---

## ✅ Checklist before moving on

- [ ] I can make a class work with `len()`, `[]`, `in`, `for` and `if`
- [ ] I can write `__eq__` and `__lt__` and sort a list of my objects
- [ ] I built a `Vector` with `+`, `-`, `*` (including `3 * v`)
- [ ] I can write a property with a validating setter, and a read-only computed property
- [ ] I can write an alternative constructor with `@classmethod` using `cls(...)`
- [ ] I can explain (and avoid) the mutable class variable bug
- [ ] I can write a dataclass with defaults, `field(default_factory=list)`, `frozen` and `order`
- [ ] I know when `__slots__` is useful
- [ ] I can create and use an `Enum`
