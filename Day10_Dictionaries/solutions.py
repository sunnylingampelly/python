"""
Day 10 - Dictionaries: solutions
Compare with your own answers. Different code can also be correct!
"""

from collections import Counter, defaultdict

# ---------------------------------------------------------------
print("\n--- Exercise 1 ---")
person = {"name": "Omar", "age": 34, "city": "Cairo"}
person["city"] = "Dubai"
person["job"] = "Engineer"
for key, value in person.items():
    print(f"{key}: {value}")

# ---------------------------------------------------------------
print("\n--- Exercise 2 ---")
capitals = {"France": "Paris", "Japan": "Tokyo", "Kenya": "Nairobi"}
to_check = ["France", "Japan", "Peru"]
for country in to_check:
    print(f"{country}: {capitals.get(country, 'unknown')}")

# ---------------------------------------------------------------
print("\n--- Exercise 3 ---")
price_list = {"bread": 2.50, "milk": 1.20, "eggs": 3.00, "cheese": 5.40}
cart = {"bread": 2, "milk": 3, "cheese": 1}
total = 0
for item, qty in cart.items():
    total += price_list[item] * qty
print(f"Total: ${total:.2f}")

# ---------------------------------------------------------------
print("\n--- Exercise 4 ---")
numbers = {"one": 1, "two": 2, "three": 3}
inverted = {}
for word, number in numbers.items():
    inverted[number] = word
print(inverted)

# ---------------------------------------------------------------
print("\n--- Exercise 5 ---")
sentence = "The sun is hot. The sun shines on the sea."
clean = sentence.lower().replace(".", "").replace(",", "")
counts = {}
for word in clean.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
top_word = max(counts, key=counts.get)
print(f"Most frequent: {top_word} ({counts[top_word]})")

# ---------------------------------------------------------------
print("\n--- Exercise 6 ---")
defaults = {"theme": "light", "font": 12, "lang": "en", "autosave": True}
team = {"font": 14, "lang": "pt"}
user = {"theme": "dark", "font": 16}
config = defaults | team | user      # the right-most value wins
print(config)

# ---------------------------------------------------------------
print("\n--- Exercise 7 ---")
animals = ["cat", "horse", "dog", "lion", "zebra", "owl"]
by_length = {}
for a in animals:
    by_length.setdefault(len(a), []).append(a)
print(by_length)

# ---------------------------------------------------------------
print("\n--- Exercise 8 ---")
company = {
    "name": "PyTech",
    "ceo": {"name": "Maria", "since": 2019},
    "teams": {
        "dev": ["Ana", "Ben", "Cy"],
        "design": ["Leo"],
        "sales": ["Dee"],
    },
}
print("CEO:", company["ceo"]["name"])
print("Dev team size:", len(company["teams"]["dev"]))
company["teams"]["design"].append("Zoe")
print("Design team:", company["teams"]["design"])
total_people = 0
for members in company["teams"].values():
    total_people += len(members)
print("Total employees:", total_people)

# ---------------------------------------------------------------
print("\n--- Exercise 9 ---")
sales = ["coffee", "tea", "coffee", "cake", "tea", "coffee", "juice", "tea", "coffee"]
sold = Counter(sales)
print("Top 2:", sold.most_common(2))
print("Tea sold:", sold["tea"])

# ---------------------------------------------------------------
print("\n--- Exercise 10 ---")
staff = [
    {"name": "Ana", "dept": "IT", "salary": 5000},
    {"name": "Ben", "dept": "HR", "salary": 4200},
    {"name": "Cy", "dept": "IT", "salary": 6100},
    {"name": "Dee", "dept": "Sales", "salary": 3900},
    {"name": "Eve", "dept": "HR", "salary": 4500},
    {"name": "Fin", "dept": "IT", "salary": 5200},
]
salaries = defaultdict(list)          # dept -> list of salaries
for person in staff:
    salaries[person["dept"]].append(person["salary"])
for dept, values in salaries.items():
    total = sum(values)
    average = total / len(values)
    print(f"{dept}: {len(values)} people, total {total}, average {average:.0f}")

# ---------------------------------------------------------------
print("\n--- Exercise 11 ---")
inventory = {"pen": 20, "book": 2, "bag": 1}
orders = [("pen", 5), ("book", 3), ("laptop", 1), ("book", 2), ("bag", 1)]
for product, qty in orders:
    if product not in inventory:
        print(f"{product}: not sold here")
    elif inventory[product] < qty:
        print(f"{product}: only {inventory[product]} left")
    else:
        inventory[product] -= qty
        print(f"{product}: sold {qty}")
out_of_stock = []
for product, stock in inventory.items():
    if stock == 0:
        out_of_stock.append(product)
print("Out of stock:", sorted(out_of_stock))
print(inventory)

# ---------------------------------------------------------------
print("\n--- Exercise 12 ---")
words = ["listen", "silent", "evil", "vile", "dusty", "enlist", "python", "live", "study"]
groups = defaultdict(list)
for w in words:
    key = "".join(sorted(w))      # "listen" and "silent" both -> "eilnst"
    groups[key].append(w)
for group in groups.values():
    if len(group) > 1:
        print(group)
