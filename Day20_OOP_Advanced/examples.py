"""
Day 20 - OOP Part 3: dunder methods, @property, class/static methods,
dataclasses, __slots__, Enum
Run:  python examples.py
"""

from dataclasses import dataclass, field, asdict, FrozenInstanceError
from datetime import date
from enum import Enum, auto


# ------------------------------------------------------------------
print("\n=== 1. __str__ and __repr__ ===")
# ------------------------------------------------------------------
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"


p = Point(1, 2)
print(p)          # uses __str__
print(repr(p))    # uses __repr__
print([p])        # lists show repr of items


# ------------------------------------------------------------------
print("\n=== 2. Container dunders: __len__, __getitem__, __contains__, __iter__ ===")
# ------------------------------------------------------------------
class Playlist:
    def __init__(self, name, songs):
        self.name = name
        self.songs = list(songs)

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        return self.songs[index]  # ints and slices both work

    def __contains__(self, song):
        return song in self.songs

    def __iter__(self):
        return iter(self.songs)

    def __repr__(self):
        return f"Playlist({self.name!r}, {len(self)} songs)"


pl = Playlist("Chill", ["Song A", "Song B", "Song C"])
print(pl)
print("len:", len(pl))
print("pl[0]:", pl[0], "| pl[-1]:", pl[-1], "| pl[0:2]:", pl[0:2])
print("'Song B' in pl:", "Song B" in pl)
for song in pl:
    print("  playing", song)


# ------------------------------------------------------------------
print("\n=== 3. __bool__ and __call__ ===")
# ------------------------------------------------------------------
class Cart:
    def __init__(self):
        self.items = []

    def __bool__(self):
        return len(self.items) > 0


cart = Cart()
print("Cart is empty" if not cart else "Cart has items")
cart.items.append("apple")
print("Cart is empty" if not cart else "Cart has items")


class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, x):
        return x * self.factor


double = Multiplier(2)
print("double(10) =", double(10), "| callable:", callable(double))
print("map with a callable object:", list(map(Multiplier(3), [1, 2, 3])))


# ------------------------------------------------------------------
print("\n=== 4. __eq__ and __lt__ (comparing and sorting) ===")
# ------------------------------------------------------------------
class Book:
    def __init__(self, title, pages):
        self.title, self.pages = title, pages

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return (self.title, self.pages) == (other.title, other.pages)

    def __lt__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.pages < other.pages

    def __repr__(self):
        return f"Book({self.title!r}, {self.pages})"


books = [Book("Dune", 600), Book("Hobbit", 300), Book("Emma", 450)]
print("Equal by value:", Book("Dune", 600) == Book("Dune", 600))
print("Compare to a string:", Book("Dune", 600) == "Dune")
print("Sorted:", sorted(books))
print("Shortest:", min(books))


# ------------------------------------------------------------------
print("\n=== 5. Operator overloading: Vector ===")
# ------------------------------------------------------------------
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):  # for 3 * v
        return self * scalar

    def __neg__(self):
        return Vector(-self.x, -self.y)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __eq__(self, other):
        return isinstance(other, Vector) and (self.x, self.y) == (other.x, other.y)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


a, b = Vector(1, 2), Vector(3, 4)
print("a + b =", a + b)
print("b - a =", b - a)
print("a * 3 =", a * 3, "| 3 * a =", 3 * a)
print("-a =", -a, "| abs(b) =", abs(b))
print("a + b == Vector(4, 6):", a + b == Vector(4, 6))


# ------------------------------------------------------------------
print("\n=== 6. Operator overloading: Money ===")
# ------------------------------------------------------------------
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

    def __radd__(self, other):  # sum() starts with 0 + first item
        if other == 0:
            return self
        return self.__add__(other)

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"


prices = [Money(9.99), Money(5.01), Money(10)]
print("sum(prices) =", sum(prices))
print("Money(5) + Money(2.5) =", Money(5) + Money(2.5))
try:
    Money(5, "EUR") + Money(5, "USD")
except ValueError as e:
    print("ValueError:", e)


# ------------------------------------------------------------------
print("\n=== 7. @property: getter, setter, validation, computed ===")
# ------------------------------------------------------------------
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age  # goes through the setter

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Age must be a non-negative integer")
        self._age = value


person = Person("Ana", 30)
person.age = 31
print("Age:", person.age)
try:
    person.age = -5
except ValueError as e:
    print("ValueError:", e)


class Rectangle:
    def __init__(self, w, h):
        self.w, self.h = w, h

    @property
    def area(self):  # read-only, computed
        return self.w * self.h


r = Rectangle(2, 3)
print("area:", r.area)
r.w = 10
print("area after w=10:", r.area)
try:
    r.area = 5
except AttributeError as e:
    print("AttributeError:", e)


# ------------------------------------------------------------------
print("\n=== 8. @classmethod and @staticmethod ===")
# ------------------------------------------------------------------
class Member:
    def __init__(self, name, birth_year):
        self.name = name
        self.birth_year = birth_year

    @classmethod
    def from_string(cls, text):
        name, year = text.split("-")
        return cls(name, int(year))

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["birth_year"])

    @staticmethod
    def is_adult_year(birth_year):
        return date.today().year - birth_year >= 18

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r}, {self.birth_year})"


class VipMember(Member):
    pass


print(Member.from_string("Ana-1995"))
print(Member.from_dict({"name": "Bo", "birth_year": 2001}))
print(VipMember.from_string("Cy-1990"), "<- cls() built a VipMember")
print("is_adult_year(1990):", Member.is_adult_year(1990))
print("is_adult_year(2024):", Member.is_adult_year(2024))


# ------------------------------------------------------------------
print("\n=== 9. Class variables vs instance variables (pitfalls) ===")
# ------------------------------------------------------------------
class Dog:
    species = "Canis familiaris"  # shared
    count = 0

    def __init__(self, name):
        self.name = name   # per object
        Dog.count += 1


d1, d2 = Dog("Rex"), Dog("Max")
print(d1.species, "|", d2.species, "| count:", Dog.count)


class BadStudent:
    grades = []  # BUG: one list for all students

    def __init__(self, name):
        self.name = name


class GoodStudent:
    def __init__(self, name):
        self.name = name
        self.grades = []  # each student gets their own list


s1, s2 = BadStudent("A"), BadStudent("B")
s1.grades.append(90)
print("BadStudent s2.grades:", s2.grades, "<- shared by mistake")
g1, g2 = GoodStudent("A"), GoodStudent("B")
g1.grades.append(90)
print("GoodStudent g2.grades:", g2.grades)


class Counter:
    count = 0

    def increment(self):
        self.count += 1  # creates an INSTANCE attribute


c = Counter()
c.increment()
print("c.count:", c.count, "| Counter.count:", Counter.count)


# ------------------------------------------------------------------
print("\n=== 10. @dataclass basics ===")
# ------------------------------------------------------------------
@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0


prod = Product("Pen", 1.5, 10)
print(prod)
print("equal:", prod == Product("Pen", 1.5, 10))
print("asdict:", asdict(prod))


@dataclass
class Order:
    customer: str
    items: list[str] = field(default_factory=list)  # new list each time
    note: str = field(default="", repr=False)       # hidden from repr


o1, o2 = Order("Ana"), Order("Bo")
o1.items.append("Pen")
print(o1, "|", o2)


@dataclass
class Temperature:
    celsius: float

    def __post_init__(self):
        if self.celsius < -273.15:
            raise ValueError("Below absolute zero!")

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32


print("20 C =", Temperature(20).fahrenheit, "F")
try:
    Temperature(-300)
except ValueError as e:
    print("ValueError:", e)


# ------------------------------------------------------------------
print("\n=== 11. @dataclass(frozen=True, order=True) ===")
# ------------------------------------------------------------------
@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int
    patch: int = 0


v1, v2 = Version(1, 4), Version(1, 10, 2)
print("v1 < v2:", v1 < v2)
print("sorted:", sorted([v2, v1]))
print("as dict key:", {v1: "old", v2: "new"}[v1])
try:
    v1.major = 2
except FrozenInstanceError as e:
    print("FrozenInstanceError:", e)


# ------------------------------------------------------------------
print("\n=== 12. __slots__ ===")
# ------------------------------------------------------------------
class Pixel:
    __slots__ = ("x", "y", "color")

    def __init__(self, x, y, color):
        self.x, self.y, self.color = x, y, color


px = Pixel(1, 2, "red")
print("Pixel:", px.x, px.y, px.color)
try:
    px.size = 5
except AttributeError as e:
    print("AttributeError:", e)
print("has __dict__?", hasattr(px, "__dict__"))


# ------------------------------------------------------------------
print("\n=== 13. Enum ===")
# ------------------------------------------------------------------
class Status(Enum):
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"


class Color(Enum):
    RED = auto()
    GREEN = auto()
    BLUE = auto()


s = Status.SHIPPED
print(s, "|", s.name, "|", s.value)
print("by value:", Status("delivered"), "| by name:", Status["PENDING"])
print("all colors:", [(c.name, c.value) for c in Color])
print("Status.SHIPPED == 'shipped':", Status.SHIPPED == "shipped")

match s:
    case Status.PENDING:
        print("Waiting")
    case Status.SHIPPED:
        print("On the way")
    case Status.DELIVERED:
        print("Arrived")
