"""
Day 10 - Dictionaries: runnable examples
Run:  python examples.py
"""

import copy
import json
from collections import Counter, defaultdict

print("\n=== 1. What is a dictionary? ===")
phone_book = {"Ana": "555-1234", "Ben": "555-9876"}
print("Ana's number:", phone_book["Ana"])

print("\n=== 2. Creating dictionaries ===")
empty = {}
user = {"name": "Lena", "age": 29, "is_admin": False}
also_user = dict(name="Lena", age=29)
from_pairs = dict([("a", 1), ("b", 2)])
from_zip = dict(zip(["x", "y"], [10, 20]))
defaults = dict.fromkeys(["red", "green"], 0)
print("empty:", empty)
print("user:", user)
print("dict(name=..., age=...):", also_user)
print("from pairs:", from_pairs)
print("from zip:", from_zip)
print("fromkeys:", defaults)
print("len(user) =", len(user))
d = {"a": 1, "a": 2}
print("duplicate keys -> last wins:", d)

print("\n=== 3. Reading values: [] vs get() ===")
user = {"name": "Lena", "age": 29}
print("user['name'] =", user["name"])
# user["email"] -> KeyError: 'email'
print("user.get('email') =", user.get("email"))
print("user.get('email', 'no email') =", user.get("email", "no email"))
print("'age' in user:", "age" in user)
print("29 in user:", 29 in user, "(checks KEYS)")
print("29 in user.values():", 29 in user.values())

print("\n=== 4. Add / update / delete ===")
stock = {"apple": 10, "banana": 5}
stock["cherry"] = 20
stock["apple"] = 12
stock["banana"] += 3
print("after add/update:", stock)
del stock["cherry"]
print("after del:", stock)
qty = stock.pop("banana")
print("pop('banana') returned", qty, "->", stock)
print("pop('kiwi', 0) returned", stock.pop("kiwi", 0))
stock.clear()
print("after clear():", stock)
d = {"a": 1, "b": 2, "c": 3}
print("popitem() ->", d.popitem(), "| left:", d)

print("\n=== 5. Looping ===")
prices = {"coffee": 3.5, "tea": 2.0, "cake": 4.25}
print("keys:", end=" ")
for item in prices:
    print(item, end=" ")
print()
print("values:", list(prices.values()), "| total:", sum(prices.values()))
print("items:")
for item, price in prices.items():
    print(f"  {item:<8} ${price:>5.2f}")
print("sorted by key:", end=" ")
for item in sorted(prices):
    print(item, end=" ")
print()
print("sorted by value (high to low):")
for item, price in sorted(prices.items(), key=lambda pair: pair[1], reverse=True):
    print(" ", item, price)
print("most expensive:", max(prices, key=prices.get))
# Safe delete while looping: loop over a COPY of the keys
cheap_removed = dict(prices)
for k in list(cheap_removed):
    if cheap_removed[k] < 3:
        del cheap_removed[k]
print("without cheap items:", cheap_removed)

print("\n=== 6. update / setdefault / copy ===")
settings = {"theme": "light", "font": 12}
settings.update({"theme": "dark", "lang": "en"})
print("after update:", settings)
d = {}
d.setdefault("fruits", []).append("apple")
d.setdefault("fruits", []).append("pear")
print("setdefault:", d)
print("setdefault returns the existing value:", d.setdefault("fruits", []))
original = {"tags": ["a"]}
shallow = original.copy()
shallow["tags"].append("b")
print("after changing the shallow copy, original =", original)
original = {"tags": ["a"]}
deep = copy.deepcopy(original)
deep["tags"].append("b")
print("after changing the deep copy,    original =", original)

print("\n=== 7. Merging with | and |= ===")
defaults = {"theme": "light", "font": 12, "lang": "en"}
user_prefs = {"theme": "dark"}
config = defaults | user_prefs
print("defaults | user_prefs =", config)
print("old style {**a, **b}   =", {**defaults, **user_prefs})
defaults |= {"font": 14}
print("after defaults |= {...}:", defaults)

print("\n=== 8. Nested dictionaries (JSON-like) ===")
user = {
    "id": 101,
    "name": "Lena",
    "address": {"city": "Berlin", "zip": "10115"},
    "skills": ["python", "sql"],
    "projects": [
        {"title": "Website", "stars": 12},
        {"title": "Bot", "stars": 40},
    ],
}
print("city:", user["address"]["city"])
print("first skill:", user["skills"][0])
print("second project title:", user["projects"][1]["title"])
user["address"]["city"] = "Munich"
user["skills"].append("docker")
print("new city:", user["address"]["city"], "| skills:", user["skills"])
print("safe nested get:", user.get("contact", {}).get("phone", "N/A"))
total_stars = 0
for project in user["projects"]:
    total_stars += project["stars"]
print("total stars:", total_stars)
print("pretty JSON of the address:")
print(json.dumps(user["address"], indent=2))

employees = [
    {"name": "Ana", "dept": "IT", "salary": 5000},
    {"name": "Ben", "dept": "HR", "salary": 4200},
    {"name": "Cy", "dept": "IT", "salary": 6100},
]
print("IT employees:", end=" ")
for e in employees:
    if e["dept"] == "IT":
        print(e["name"], end=" ")
print()

print("\n=== 9. Counting pattern ===")
text = "the cat and the dog and the bird"
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
letter_counts = {}
for ch in "banana":
    letter_counts[ch] = letter_counts.get(ch, 0) + 1
print("letters in 'banana':", letter_counts)

print("\n=== 10. Grouping pattern (dict of lists) ===")
words = ["apple", "avocado", "banana", "blueberry", "cherry"]
by_letter = {}
for w in words:
    first = w[0]
    if first not in by_letter:
        by_letter[first] = []
    by_letter[first].append(w)
print("long way:      ", by_letter)
by_letter = {}
for w in words:
    by_letter.setdefault(w[0], []).append(w)
print("with setdefault:", by_letter)

print("\n=== 11a. collections.Counter ===")
votes = ["red", "blue", "red", "green", "red", "blue"]
c = Counter(votes)
print(c)
print("c['red'] =", c["red"], "| c['purple'] =", c["purple"])
print("most_common(2):", c.most_common(2))
print("most common letter in 'mississippi':", Counter("mississippi").most_common(1))
words_counter = Counter("the cat and the dog and the bird".split())
for word, n in words_counter.most_common(3):
    print(f"  {word}: {n}")

print("\n=== 11b. collections.defaultdict ===")
by_dept = defaultdict(list)
for e in employees:
    by_dept[e["dept"]].append(e["name"])
print("names by department:", dict(by_dept))
salary_by_dept = defaultdict(int)
for e in employees:
    salary_by_dept[e["dept"]] += e["salary"]
print("salary by department:", dict(salary_by_dept))
totals = defaultdict(int)
totals["apple"] += 5
print("apple:", totals["apple"], "| kiwi:", totals["kiwi"], "(kiwi was created!)")
print("keys now:", list(totals))

print("\n=== 12. Dict as a fast lookup table ===")
country_codes = {"PT": "Portugal", "DE": "Germany", "IN": "India", "BR": "Brazil"}
for code in ["DE", "IN", "XX"]:
    print(f"  {code} -> {country_codes.get(code, 'Unknown country')}")

print("\nDone! All Day 10 examples ran.")
