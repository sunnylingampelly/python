"""
Day 10 - Dictionaries: exercises
Write your code under each "# Your code here".
Run often:  python exercises.py

Difficulty:  🟢 Easy   🟡 Medium   🔴 Hard
"""

print("Day 10 exercises - dictionaries")

# ---------------------------------------------------------------
# Exercise 1 🟢 - Profile card
# Create a dict `person` with keys name="Omar", age=34, city="Cairo".
# Then: change city to "Dubai", add a key "job" = "Engineer",
# and print each key and value on its own line.
# Expected output:
#   name: Omar
#   age: 34
#   city: Dubai
#   job: Engineer
# Your code here


# ---------------------------------------------------------------
# Exercise 2 🟢 - Safe lookup
# Print the capital of each country in `to_check`.
# If the country is not in the dict, print "unknown".
# Expected output:
#   France: Paris
#   Japan: Tokyo
#   Peru: unknown
capitals = {"France": "Paris", "Japan": "Tokyo", "Kenya": "Nairobi"}
to_check = ["France", "Japan", "Peru"]
# Your code here


# ---------------------------------------------------------------
# Exercise 3 🟢 - Shopping bill
# Calculate the total of the cart using the price list.
# Expected output:
#   Total: $14.00
price_list = {"bread": 2.50, "milk": 1.20, "eggs": 3.00, "cheese": 5.40}
cart = {"bread": 2, "milk": 3, "cheese": 1}     # item -> quantity
# Your code here


# ---------------------------------------------------------------
# Exercise 4 🟢 - Invert a dictionary
# Swap keys and values.
# Expected output:
#   {1: 'one', 2: 'two', 3: 'three'}
numbers = {"one": 1, "two": 2, "three": 3}
# Your code here


# ---------------------------------------------------------------
# Exercise 5 🟡 - Word counter (by hand)
# Count how many times each word appears. Ignore case and the
# punctuation characters . and , (hint: lower() and replace()).
# Use the counting pattern with .get() - NOT Counter.
# Then print the most frequent word and its count.
# Expected output:
#   {'the': 3, 'sun': 2, 'is': 1, 'hot': 1, 'shines': 1, 'on': 1, 'sea': 1}
#   Most frequent: the (3)
sentence = "The sun is hot. The sun shines on the sea."
# Your code here


# ---------------------------------------------------------------
# Exercise 6 🟡 - Merge settings
# Combine the three dicts so that user settings override team settings,
# and team settings override defaults. Use the | operator.
# Expected output:
#   {'theme': 'dark', 'font': 16, 'lang': 'pt', 'autosave': True}
defaults = {"theme": "light", "font": 12, "lang": "en", "autosave": True}
team = {"font": 14, "lang": "pt"}
user = {"theme": "dark", "font": 16}
# Your code here


# ---------------------------------------------------------------
# Exercise 7 🟡 - Group by length
# Group the words by their length (dict of lists).
# Expected output:
#   {3: ['cat', 'dog', 'owl'], 5: ['horse', 'zebra'], 4: ['lion']}
animals = ["cat", "horse", "dog", "lion", "zebra", "owl"]
# Your code here


# ---------------------------------------------------------------
# Exercise 8 🟡 - Nested data
# Using the `company` dict:
#   a) print the CEO's name
#   b) print the number of employees in the "dev" team
#   c) add "Zoe" to the "design" team and print the design team
#   d) print the total number of employees in all teams
# Expected output:
#   CEO: Maria
#   Dev team size: 3
#   Design team: ['Leo', 'Zoe']
#   Total employees: 6
company = {
    "name": "PyTech",
    "ceo": {"name": "Maria", "since": 2019},
    "teams": {
        "dev": ["Ana", "Ben", "Cy"],
        "design": ["Leo"],
        "sales": ["Dee"],
    },
}
# Your code here


# ---------------------------------------------------------------
# Exercise 9 🟡 - Counter
# Use collections.Counter to find the 2 most sold products and
# how many times "tea" was sold.
# Expected output:
#   Top 2: [('coffee', 4), ('tea', 3)]
#   Tea sold: 3
sales = ["coffee", "tea", "coffee", "cake", "tea", "coffee", "juice", "tea", "coffee"]
# Your code here


# ---------------------------------------------------------------
# Exercise 10 🔴 - Report from a list of dicts
# For each department print: number of people, total salary and
# average salary (no decimals). Use defaultdict or setdefault.
# Expected output:
#   IT: 3 people, total 16300, average 5433
#   HR: 2 people, total 8700, average 4350
#   Sales: 1 people, total 3900, average 3900
staff = [
    {"name": "Ana", "dept": "IT", "salary": 5000},
    {"name": "Ben", "dept": "HR", "salary": 4200},
    {"name": "Cy", "dept": "IT", "salary": 6100},
    {"name": "Dee", "dept": "Sales", "salary": 3900},
    {"name": "Eve", "dept": "HR", "salary": 4500},
    {"name": "Fin", "dept": "IT", "salary": 5200},
]
# Your code here


# ---------------------------------------------------------------
# Exercise 11 🔴 Mini-challenge - Inventory system
# Process the list of orders against the inventory:
#   - if the product doesn't exist: print "<product>: not sold here"
#   - if there is not enough stock: print "<product>: only <n> left"
#   - otherwise reduce the stock and print "<product>: sold <qty>"
# Finally print the products with stock 0 (sorted), and the final inventory.
# Expected output:
#   pen: sold 5
#   book: only 2 left
#   laptop: not sold here
#   book: sold 2
#   bag: sold 1
#   Out of stock: ['bag', 'book']
#   {'pen': 15, 'book': 0, 'bag': 0}
inventory = {"pen": 20, "book": 2, "bag": 1}
orders = [("pen", 5), ("book", 3), ("laptop", 1), ("book", 2), ("bag", 1)]
# Your code here


# ---------------------------------------------------------------
# Exercise 12 🔴 Mini-challenge - Anagram groups
# Group words that are anagrams of each other (same letters, different
# order). Hint: "".join(sorted(word)) gives the same "key" for anagrams.
# Print only the groups with more than one word.
# Expected output:
#   ['listen', 'silent', 'enlist']
#   ['evil', 'vile', 'live']
#   ['dusty', 'study']
words = ["listen", "silent", "evil", "vile", "dusty", "enlist", "python", "live", "study"]
# Your code here
