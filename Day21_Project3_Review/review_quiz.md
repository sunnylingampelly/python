# 📝 Week 3 Review Quiz (Days 15–20)

Answer each question on paper or in your head **first**. The answers are at the bottom.
Score: 18–20 = excellent · 14–17 = good, review weak spots · below 14 = re-read the notes of those days.

---

### Modules, packages, pip, venv (Day 15)

**1.** What is the difference between a module and a package?

**2.** What does this code do, and why is it useful?
```python
if __name__ == "__main__":
    main()
```

**3.** Why should you use a virtual environment for each project? Which command creates one?

### Files, JSON, pathlib (Day 16)

**4.** What is the advantage of `with open(...) as f:` compared to `f = open(...)`?

**5.** What is the difference between the file modes `"w"` and `"a"`?

**6.** What does this print?
```python
import json
data = {"name": "Ana", "tags": ("a", "b")}
print(json.loads(json.dumps(data)))
```

**7.** Why is `Path(__file__).parent / "data.json"` better than just `"data.json"`?

### Exceptions and logging (Day 17)

**8.** In `try / except / else / finally`, when does the `else` block run? When does `finally` run?

**9.** What is wrong with this code?
```python
try:
    number = int(input("Number: "))
except:
    pass
```

**10.** Write a custom exception `NegativeAmountError` and raise it with a message.

### OOP (Days 18–20)

**11.** What is `self`?

**12.** What does this print?
```python
class A:
    def hi(self): return "A"
class B(A):
    def hi(self): return "B" + super().hi()
class C(A):
    def hi(self): return "C" + super().hi()
class D(B, C):
    pass
print(D().hi())
```

**13.** What is the difference between "is-a" and "has-a"? Give one example of each.

**14.** What happens when you run this?
```python
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): ...
class Square(Shape):
    pass
s = Square()
```

**15.** What does Python do with an attribute named `self.__secret` inside class `Box`?

**16.** Which dunder method do you need so that `len(obj)` works? And for `obj1 + obj2`? And for `x in obj`?

**17.** What is printed, and why?
```python
class Team:
    players = []
    def __init__(self, name):
        self.name = name
t1, t2 = Team("Red"), Team("Blue")
t1.players.append("Ana")
print(t2.players)
```

**18.** What is the difference between `@classmethod` and `@staticmethod`? Give a typical use of a classmethod.

**19.** Fix this dataclass:
```python
from dataclasses import dataclass
@dataclass
class Cart:
    owner: str
    items: list = []
```

**20.** Write a `@property` called `email` with a setter that raises `ValueError` if the value has no `"@"`.

---
---

## ✅ Answers

**1.** A **module** is one `.py` file. A **package** is a folder that contains modules (and usually an `__init__.py`), so you can organise many modules: `import mypackage.utils`.

**2.** `main()` runs only when the file is executed directly (`python file.py`), **not** when the file is imported by another file. This lets a file be both a runnable script and an importable module.

**3.** Each project gets its own isolated set of packages and versions, so projects don't break each other. Create one with `python -m venv .venv` (activate in PowerShell: `.venv\Scripts\Activate.ps1`).

**4.** `with` closes the file automatically, even if an error happens inside the block.

**5.** `"w"` creates the file or **erases** it before writing. `"a"` **appends** to the end and keeps existing content.

**6.** `{'name': 'Ana', 'tags': ['a', 'b']}` — JSON has no tuples, so the tuple comes back as a **list**.

**7.** A plain relative path depends on the folder you **run** the program from (the current working directory). `Path(__file__).parent` is always the folder of the script, so the file is found no matter where you start Python.

**8.** `else` runs only if **no exception** happened in `try`. `finally` runs **always** (error or not, even after `return`).

**9.** The bare `except:` catches **everything** (even `KeyboardInterrupt`) and `pass` hides the error, so `number` may not exist later and you won't know why. Better:
```python
try:
    number = int(input("Number: "))
except ValueError:
    print("Please type a whole number.")
```

**10.**
```python
class NegativeAmountError(Exception):
    pass

raise NegativeAmountError("Amount must be positive, got -5")
```

**11.** `self` is the **object the method was called on**. `dog.bark()` is really `Dog.bark(dog)`, so inside `bark`, `self` is `dog`.

**12.** `BCA`. The MRO of `D` is `D → B → C → A → object`. `super()` in `B` goes to the **next class in the MRO**, which is `C`, not `A`.

**13.** "is-a" = **inheritance** (a `Manager` is an `Employee`, `class Manager(Employee)`). "has-a" = **composition** (a `Car` has an `Engine`, `self.engine = Engine()`).

**14.** `TypeError: Can't instantiate abstract class Square without an implementation for abstract method 'area'`. `Square` must implement `area()`.

**15.** **Name mangling**: it is renamed to `_Box__secret`. `obj.__secret` gives `AttributeError` from outside, but `obj._Box__secret` still works. It's for avoiding name clashes in subclasses, not for security.

**16.** `__len__` for `len(obj)`, `__add__` for `+`, `__contains__` for `in` (Python can also fall back to `__iter__` for `in`).

**17.** `['Ana']`. `players` is a **class variable**, so one list is shared by all teams. Fix: `self.players = []` inside `__init__`.

**18.** A **classmethod** gets the class (`cls`) as first argument; a **staticmethod** gets nothing automatically. Typical classmethod use: an **alternative constructor**, e.g. `Person.from_string("Ana-1995")` returning `cls(name, year)`.

**19.** Mutable defaults are not allowed (`ValueError`). Use `field(default_factory=list)`:
```python
from dataclasses import dataclass, field
@dataclass
class Cart:
    owner: str
    items: list = field(default_factory=list)
```

**20.**
```python
class User:
    def __init__(self, email):
        self.email = email          # uses the setter

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email address")
        self._email = value
```
