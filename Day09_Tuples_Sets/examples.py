"""
Day 9 - Tuples and Sets: runnable examples
Run:  python examples.py
Note: sets have no order, so we often print sorted(my_set) to get
a stable, readable output.
"""

import time
from collections import namedtuple

print("\n=== 1. Creating and reading tuples ===")
point = (3, 7)
rgb = (255, 128, 0)
person = ("Maria", 29, "Lisbon")
empty = ()
print("point:", point, "| rgb:", rgb, "| person:", person, "| empty:", empty)
print("point[0] =", point[0])
print("person[-1] =", person[-1])
print("rgb[0:2] =", rgb[0:2])
print("len(person) =", len(person))
print("'Lisbon' in person:", "Lisbon" in person)
for item in person:
    print("  item:", item)

print("\n=== 2. Immutability ===")
t = (1, 2, 2, 3, 2)
print("count(2) =", t.count(2), "| index(3) =", t.index(3))
point = (3, 7)
# point[0] = 10   -> TypeError: 'tuple' object does not support item assignment
point = (10, point[1])          # create a NEW tuple instead
print("new point:", point)
colors = ("red", "green")
colors = colors + ("blue",)
print("colors:", colors)
t2 = (1, [2, 3])                # a tuple that holds a list
t2[1].append(4)                 # the inner list can still change!
print("tuple with a list inside:", t2)

print("\n=== 3. The single-element tuple trap ===")
a = (5)
b = (5,)
c = 5,
print("type of (5):  ", type(a))
print("type of (5,): ", type(b))
print("type of 5,:   ", type(c))
print("tuple([1, 2, 3]) =", tuple([1, 2, 3]))
print("tuple('abc') =", tuple("abc"))

print("\n=== 4. Packing and unpacking ===")
packed = 1, 2, 3
print("packed:", packed)
name, age, city = ("Maria", 29, "Lisbon")
print("name:", name, "| age:", age, "| city:", city)
first, *others = (10, 20, 30, 40)
print("first:", first, "| others:", others, "(a list)")
x = 1
y = 2
x, y = y, x
print("after swap: x =", x, "y =", y)
name, _, city = ("Maria", 29, "Lisbon")
print("ignored the age with _ ->", name, city)
students = [("Ana", 91), ("Ben", 78), ("Cy", 85)]
for name, score in students:
    print(f"  {name}: {score}")
print("enumerate gives tuples:", list(enumerate(["a", "b"])))
print("zip gives tuples:", list(zip([1, 2], ["x", "y"])))
print("divmod(17, 5) =", divmod(17, 5))
hours, minutes = divmod(135, 60)
print(f"135 minutes = {hours}h {minutes}m")

print("\n=== 5. Tuples as dictionary keys ===")
city_at = {
    (40.71, -74.00): "New York",
    (51.50, -0.12): "London",
}
print("city at (51.50, -0.12):", city_at[(51.50, -0.12)])
board = {("e", 4): "white pawn", ("d", 8): "black queen"}
print("piece on d8:", board[("d", 8)])
print("hash((1, 2)) works:", isinstance(hash((1, 2)), int))
# hash([1, 2]) -> TypeError: unhashable type: 'list'

print("\n=== 6. namedtuple ===")
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 7)
print(p, "| p.x =", p.x, "| p.y =", p.y, "| p[0] =", p[0])
Employee = namedtuple("Employee", "name role salary")
e = Employee("Lena", "Developer", 52000)
print(f"{e.name} works as {e.role} and earns {e.salary:,}")
e2 = e._replace(salary=60000)
print("after _replace:", e2)
print("original is unchanged:", e)
px, py = p                       # unpacking still works
print("unpacked namedtuple:", px, py)

print("\n=== 7. Creating sets ===")
fruits = {"apple", "banana", "apple", "cherry"}
print("fruits (sorted):", sorted(fruits), "| len:", len(fruits))
print("set([1, 2, 2, 3, 3, 3]) =", set([1, 2, 2, 3, 3, 3]))
print("letters of 'hello':", sorted(set("hello")))
empty_set = set()
not_a_set = {}
print("type of set():", type(empty_set), "| type of {}:", type(not_a_set))
emails = ["a@x.com", "b@x.com", "a@x.com", "c@x.com", "b@x.com"]
print("unique emails:", sorted(set(emails)))
print("unique, original order kept:", list(dict.fromkeys(emails)))

print("\n=== 8. Adding and removing ===")
tags = {"python", "sql"}
tags.add("excel")
tags.add("python")               # duplicate -> ignored
print("after add:", sorted(tags))
tags.update(["git", "docker"])
print("after update:", sorted(tags))
tags.remove("sql")
print("after remove('sql'):", sorted(tags))
tags.discard("java")             # not there -> no error
print("after discard('java'):", sorted(tags))
removed = tags.pop()
print("pop() removed one arbitrary item; items left:", len(tags))
tags.clear()
print("after clear():", tags)

print("\n=== 9. Set math ===")
python_devs = {"Ana", "Ben", "Cy", "Dee"}
sql_devs = {"Cy", "Dee", "Eve"}
print("union        | :", sorted(python_devs | sql_devs))
print("intersection & :", sorted(python_devs & sql_devs))
print("difference   - :", sorted(python_devs - sql_devs))
print("sql - python   :", sorted(sql_devs - python_devs))
print("symmetric    ^ :", sorted(python_devs ^ sql_devs))
print("method union with a list:", sorted(python_devs.union(["Zed"])))
all_students = {"Ana", "Ben", "Cy", "Dee", "Eve"}
submitted = {"Ana", "Cy", "Eve"}
print("did not submit homework:", sorted(all_students - submitted))

print("\n=== 10. Subset / superset / disjoint ===")
required = {"python", "sql"}
skills = {"python", "sql", "excel"}
print("required <= skills:", required <= skills)
print("required.issubset(skills):", required.issubset(skills))
print("skills >= required:", skills >= required)
print("required < skills (proper subset):", required < skills)
print("{'a'}.isdisjoint({'b'}):", {"a"}.isdisjoint({"b"}))
a = {1, 2, 3}
a |= {4}
a &= {1, 2, 4}
print("in-place update result:", a)

print("\n=== 11. frozenset ===")
fs = frozenset([1, 2, 3])
print(fs)
print("fs | {4} =", fs | {4})
# fs.add(4) -> AttributeError: 'frozenset' object has no attribute 'add'
teams = {frozenset({"Ana", "Ben"}), frozenset({"Cy", "Dee"})}
print("team {Ben, Ana} exists:", frozenset({"Ben", "Ana"}) in teams)

print("\n=== 12. Performance of 'in': list vs set ===")
big_list = list(range(1_000_000))
big_set = set(big_list)
start = time.perf_counter()
for _ in range(20):
    999_999 in big_list
list_time = time.perf_counter() - start
start = time.perf_counter()
for _ in range(20):
    999_999 in big_set
set_time = time.perf_counter() - start
print(f"20 lookups in a list: {list_time:.4f} s")
print(f"20 lookups in a set:  {set_time:.6f} s")
if set_time > 0:
    print(f"The set was about {list_time / set_time:,.0f} times faster.")

print("\n=== 13. Choosing list vs tuple vs set ===")
cart = ["milk", "bread"]                 # changes over time -> list
cart.append("eggs")
birthday = (1997, 5, 14)                 # fixed record -> tuple
visitors = {"ip1", "ip2"}                # unique + fast lookup -> set
visitors.add("ip1")
print("cart (list):", cart)
print("birthday (tuple):", birthday)
print("visitors (set):", sorted(visitors))

print("\nDone! All Day 9 examples ran.")
