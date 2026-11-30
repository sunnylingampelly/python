"""
Day 20 - Solutions
Run:  python solutions.py
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum, auto


print("\n=== Exercise 1 ===")
class Card:
    def __init__(self, rank, suit):
        self.rank, self.suit = rank, suit

    def __str__(self):
        return f"{self.rank} of {self.suit}"

    def __repr__(self):
        return f"Card({self.rank!r}, {self.suit!r})"


c = Card("Ace", "Spades")
print(c)
print(repr(c))
print([c])


print("\n=== Exercise 2 ===")
class Deck:
    def __init__(self, cards):
        self.cards = list(cards)

    def __len__(self):
        return len(self.cards)

    def __getitem__(self, i):
        return self.cards[i]

    def __contains__(self, card):
        return card in self.cards


deck = Deck(["A", "K", "Q", "J"])
print(len(deck), deck[0], deck[-1], "Q" in deck, "2" in deck)


print("\n=== Exercise 3 ===")
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def diameter(self):
        return self.radius * 2

    @property
    def area(self):
        return 3.14159 * self.radius ** 2


c = Circle(2)
print(c.diameter, round(c.area, 2))
c.radius = 3
print(c.diameter)


print("\n=== Exercise 4 ===")
@dataclass
class Movie:
    title: str
    year: int
    rating: float = 0.0


m1 = Movie("Inception", 2010, 8.8)
m2 = Movie("Inception", 2010, 8.8)
print(m1)
print(m1 == m2)
print(Movie("Up", 2009))


print("\n=== Exercise 5 ===")
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance  # uses the setter

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    def deposit(self, amount):
        self.balance += amount  # getter, then setter

    def withdraw(self, amount):
        self.balance -= amount  # setter blocks negative results


acc = BankAccount("Sam", 100)
acc.deposit(50)
acc.withdraw(30)
print(acc.balance)
try:
    acc.withdraw(500)
except ValueError as e:
    print(e)


print("\n=== Exercise 6 ===")
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, k):
        return Vector(self.x * k, self.y * k)

    __rmul__ = __mul__  # 2 * v works the same way

    def __eq__(self, other):
        return isinstance(other, Vector) and (self.x, self.y) == (other.x, other.y)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


a, b = Vector(2, 3), Vector(1, 1)
print(a + b, a - b, a * 2, 2 * a)
print(abs(Vector(6, 8)), a == Vector(2, 3))


print("\n=== Exercise 7 ===")
class Student:
    def __init__(self, name, grade):
        self.name, self.grade = name, grade

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return (self.name, self.grade) == (other.name, other.grade)

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.grade < other.grade

    def __repr__(self):
        return f"Student({self.name}, {self.grade})"


students = [Student("Ana", 88), Student("Bo", 95), Student("Cy", 72)]
print(sorted(students))
print(max(students))


print("\n=== Exercise 8 ===")
class Date:
    def __init__(self, day, month, year):
        self.day, self.month, self.year = day, month, year

    @classmethod
    def from_string(cls, text):
        day, month, year = map(int, text.split("-"))
        return cls(day, month, year)

    @staticmethod
    def is_valid(text):
        try:
            datetime.strptime(text, "%d-%m-%Y")  # real calendar check
            return True
        except ValueError:
            return False

    def __str__(self):
        return f"{self.year}/{self.month:02d}/{self.day:02d}"


print(Date.from_string("24-12-2026"))
print(Date.is_valid("24-12-2026"))
print(Date.is_valid("31-02-2026"))


print("\n=== Exercise 9 ===")
@dataclass
class ShoppingList:
    owner: str
    items: list[str] = field(default_factory=list)

    def add(self, item):
        self.items.append(item)


l1, l2 = ShoppingList("Ana"), ShoppingList("Bo")
l1.add("milk")
print(l1.items, l2.items)


@dataclass(frozen=True, order=True)
class Score:
    points: int
    player: str


print(sorted([Score(50, "Ana"), Score(80, "Bo"), Score(50, "Al")]))


print("\n=== Exercise 10 ===")
class TrafficLight(Enum):
    RED = auto()
    YELLOW = auto()
    GREEN = auto()


def next_light(light):
    order = {
        TrafficLight.RED: TrafficLight.GREEN,
        TrafficLight.GREEN: TrafficLight.YELLOW,
        TrafficLight.YELLOW: TrafficLight.RED,
    }
    return order[light]


light = TrafficLight.RED
for _ in range(4):
    print(light.name)
    light = next_light(light)


print("\n=== Exercise 11 ===")
class Money:
    def __init__(self, amount, currency="EUR"):
        self.amount = round(float(amount), 2)
        self.currency = currency

    def _check(self, other):
        if not isinstance(other, Money):
            return False
        if other.currency != self.currency:
            raise ValueError(f"Cannot combine {self.currency} and {other.currency}")
        return True

    def __add__(self, other):
        if not self._check(other):
            return NotImplemented
        return Money(self.amount + other.amount, self.currency)

    def __radd__(self, other):
        if other == 0:  # sum() starts with 0
            return self
        return self.__add__(other)

    def __mul__(self, k):
        if not isinstance(k, (int, float)):
            return NotImplemented
        return Money(self.amount * k, self.currency)

    __rmul__ = __mul__

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __lt__(self, other):
        if not self._check(other):
            return NotImplemented
        return self.amount < other.amount

    @classmethod
    def from_string(cls, text):
        amount, currency = text.split()
        return cls(float(amount), currency)

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"


prices = [Money(10), Money(2.5), Money(7.25)]
print(sum(prices))
print(Money(3) * 3)
print(2 * Money(1.25))
print(Money.from_string("12.50 USD"))
print(Money(5) < Money(7), Money(5) == Money(5.0))
try:
    Money(1, "EUR") + Money(1, "USD")
except ValueError as e:
    print(e)


print("\n=== Exercise 12 ===")
class Category(Enum):
    FOOD = "food"
    TECH = "tech"
    BOOKS = "books"


@dataclass
class Item:
    name: str
    price: float
    qty: int
    category: Category

    def __post_init__(self):
        if self.price < 0 or self.qty < 0:
            raise ValueError("price and qty must be >= 0")

    @property
    def total_value(self):
        return self.price * self.qty


class Inventory:
    def __init__(self, items=None):
        self._items = {}  # name -> Item
        for item in items or []:
            self.add(item)

    def add(self, item):
        self._items[item.name] = item

    def __len__(self):
        return len(self._items)

    def __contains__(self, name):
        return name in self._items

    def __iter__(self):
        return iter(self._items.values())

    def __getitem__(self, name):
        return self._items[name]  # raises KeyError if missing

    def by_category(self, cat):
        return [item.name for item in self if item.category == cat]

    @property
    def total_value(self):
        return sum(item.total_value for item in self)


inv = Inventory([
    Item("Apple", 0.5, 100, Category.FOOD),
    Item("Laptop", 900, 2, Category.TECH),
    Item("Novel", 12, 10, Category.BOOKS),
    Item("Mouse", 25, 4, Category.TECH),
])
print(len(inv), "Apple" in inv, "Phone" in inv)
print(inv["Laptop"].name, inv["Laptop"].total_value)
print(inv.by_category(Category.TECH))
print(f"Total value: {inv.total_value:.2f}")
try:
    Item("Broken", -1, 5, Category.FOOD)
except ValueError as e:
    print("Error:", e)
