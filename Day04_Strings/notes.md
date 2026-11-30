# Day 4 — Strings in Depth

**Date:** Friday 4 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Create strings in different ways (quotes, multiline, raw strings)
- Use **escape characters**
- Get characters with **indexing** (including negative indexes)
- Cut out parts with **slicing** (`start:stop:step`)
- Understand that strings are **immutable**
- Use the most important **string methods**
- Format output with **f-strings** (`:.2f`, `:>10`, `:,` and more)
- Know when to use `+` and when to use `join()`
- Use `len()` and `in`

---

## 1. What is a string?

A **string** (`str`) is a **sequence of characters**: letters, digits, spaces, symbols, emojis.

> **Analogy:** A string is like a **necklace of beads**. Each bead is one character, and the
> beads are in a fixed order. You can look at any bead by its position number.

### 1.1 Creating strings

```python
single = 'Hello'
double = "Hello"
print(single == double)       # Output: True   (no difference)

quote1 = "It's a sunny day"         # ' inside "..."
quote2 = 'He said "wow"'            # " inside '...'
empty = ""                          # empty string
from_number = str(42)               # "42"
```

### 1.2 Multiline strings — triple quotes

```python
address = """Ana Silva
12 Baker Street
London"""
print(address)
# Output:
# Ana Silva
# 12 Baker Street
# London
```

You can also use `'''...'''`. Triple-quoted strings keep the line breaks exactly as typed.

---

## 2. Escape characters

A backslash `\` gives the next character a special meaning.

| Escape | Meaning |
|---|---|
| `\n` | new line |
| `\t` | tab |
| `\\` | one backslash |
| `\'` | single quote |
| `\"` | double quote |
| `\u00e9` | Unicode character (é) |

```python
print("Name:\tAna\nCity:\tRome")
# Output:
# Name:   Ana
# City:   Rome

print('It\'s fine')            # Output: It's fine
print("She said \"hi\"")       # Output: She said "hi"
print("Caf\u00e9")             # Output: Café
```

---

## 3. Raw strings

Put `r` before the quote. Backslashes are then **normal characters** — no escapes.
Very useful for Windows paths and (on Day 25) regular expressions.

```python
print("C:\new_folder\test")     # ❌ \n and \t become new line and tab!
# Output:
# C:
# ew_folder	est

print(r"C:\new_folder\test")    # ✅
# Output: C:\new_folder\test
```

---

## 4. `len()` — how many characters?

```python
print(len("Python"))       # Output: 6
print(len(""))             # Output: 0
print(len("Hi there"))     # Output: 8   (the space counts!)
```

Real example — password rule:

```python
password = "abc123"
print(len(password) >= 8)  # Output: False -> too short
```

---

## 5. Indexing — getting one character

Each character has a position number called an **index**. Counting **starts at 0**.

```
 String:    P   y   t   h   o   n
 Index:     0   1   2   3   4   5
 Negative: -6  -5  -4  -3  -2  -1
```

```python
word = "Python"
print(word[0])      # Output: P     (first)
print(word[3])      # Output: h
print(word[-1])     # Output: n     (last)
print(word[-2])     # Output: o     (second to last)
print(word[len(word) - 1])   # Output: n   (the long way to get the last one)
```

Negative indexes count **from the end**. `-1` is always the last character.

Going outside the string is an error:

```python
print(word[6])
# IndexError: string index out of range
```

---

## 6. Slicing — getting a part of a string

Syntax: `text[start:stop:step]`

- `start` — where to begin (**included**), default = beginning
- `stop` — where to end (**NOT included**), default = end
- `step` — how many to jump, default = 1

> **Analogy:** Think of the index numbers as **positions between the beads**. A slice
> `[1:4]` cuts the necklace at position 1 and at position 4 and gives you the piece between.

```python
word = "Python"
print(word[0:2])     # Output: Py      (index 0 and 1)
print(word[2:5])     # Output: tho
print(word[:3])      # Output: Pyt     (from the start)
print(word[3:])      # Output: hon     (to the end)
print(word[:])       # Output: Python  (a full copy)
print(word[-3:])     # Output: hon     (last 3 characters)
print(word[:-1])     # Output: Pytho   (everything except the last)
```

Rule: `word[:n] + word[n:] == word` — always.

### 6.1 Slicing with a step

```python
digits = "0123456789"
print(digits[::2])      # Output: 02468     (every 2nd)
print(digits[1::2])     # Output: 13579
print(digits[::3])      # Output: 0369
print(digits[2:8:2])    # Output: 246
print(digits[::-1])     # Output: 9876543210  (reversed!)
print(digits[8:2:-2])   # Output: 864         (backwards with a step)
```

`[::-1]` is the famous Python trick to **reverse** a string.

### 6.2 Slices never give IndexError

```python
word = "Python"
print(word[2:100])      # Output: thon   (stops at the end safely)
print(word[10:20])      # Output: (empty string)
```

### 6.3 Real examples

```python
date = "2026-12-04"
year = date[:4]
month = date[5:7]
day = date[8:]
print(day, month, year)
# Output: 04 12 2026

card = "4111222233334444"
print("**** **** **** " + card[-4:])
# Output: **** **** **** 4444
```

---

## 7. Strings are immutable

You **cannot change** a character inside a string.

```python
name = "jane"
name[0] = "J"
# TypeError: 'str' object does not support item assignment
```

Instead, **build a new string** and give it the same name:

```python
name = "jane"
name = "J" + name[1:]
print(name)
# Output: Jane
```

Every string method returns a **new** string; the original is never changed:

```python
city = "paris"
city.upper()
print(city)            # Output: paris   (unchanged!)
city = city.upper()    # save the result
print(city)            # Output: PARIS
```

---

## 8. String methods

A **method** is a function that belongs to a value. You call it with a dot:
`value.method()`.

### 8.1 Changing case

```python
s = "hello World"
print(s.upper())        # Output: HELLO WORLD
print(s.lower())        # Output: hello world
print(s.title())        # Output: Hello World
print(s.capitalize())   # Output: Hello world
print(s.swapcase())     # Output: HELLO wORLD
print("Straße".casefold())   # Output: strasse  (strong lower, for comparing)
```

Real use — case-insensitive comparison:

```python
answer = "YeS"
print(answer.lower() == "yes")   # Output: True
```

### 8.2 Removing spaces: `strip()`, `lstrip()`, `rstrip()`

```python
raw = "   ana@mail.com  \n"
print(raw.strip())          # Output: ana@mail.com
print(raw.lstrip())         # removes only from the left
print(raw.rstrip())         # removes only from the right
print("xxhixx".strip("x"))  # Output: hi   (remove other characters)
```

Always `strip()` text that comes from users or files.

### 8.3 `removeprefix()` and `removesuffix()` (Python 3.9+)

```python
print("Mr. Smith".removeprefix("Mr. "))      # Output: Smith
print("report.pdf".removesuffix(".pdf"))     # Output: report
```

### 8.4 Searching: `find()`, `index()`, `count()`, `startswith()`, `endswith()`

```python
text = "banana"
print(text.find("an"))       # Output: 1    (first position)
print(text.rfind("an"))      # Output: 3    (last position)
print(text.find("x"))        # Output: -1   (not found)
print(text.index("n"))       # Output: 2
# text.index("x")            # ValueError: substring not found
print(text.count("a"))       # Output: 3

file_name = "photo.jpg"
print(file_name.endswith(".jpg"))     # Output: True
print(file_name.startswith("img"))    # Output: False
print(file_name.endswith((".jpg", ".png")))   # Output: True  (several options)
```

`find()` returns `-1` when not found; `index()` raises an error. Use `in` if you only need yes/no.

### 8.5 Replacing: `replace()`

```python
msg = "I like cats. cats are cute."
print(msg.replace("cats", "dogs"))
# Output: I like dogs. dogs are cute.
print(msg.replace("cats", "dogs", 1))     # only the first one
# Output: I like dogs. cats are cute.

phone = "555-123-4567"
print(phone.replace("-", ""))
# Output: 5551234567
```

### 8.6 Splitting: `split()`

`split()` cuts a string into a **list** of pieces (lists come on Day 8; for now think
"a group of strings in `[ ]`").

```python
sentence = "Python is really fun"
print(sentence.split())
# Output: ['Python', 'is', 'really', 'fun']   (split on any spaces)

csv_line = "Ana,25,Lisbon"
print(csv_line.split(","))
# Output: ['Ana', '25', 'Lisbon']

name, age, city = csv_line.split(",")    # unpack into variables
print(name, age, city)
# Output: Ana 25 Lisbon

print("a-b-c-d".split("-", 1))
# Output: ['a', 'b-c-d']     (split only once)

print("line1\nline2".splitlines())
# Output: ['line1', 'line2']
```

### 8.7 Joining: `join()`

`join()` is the opposite of `split()`: it glues pieces together with a separator.
Syntax: `separator.join(pieces)`.

```python
words = ["Python", "is", "fun"]
print(" ".join(words))       # Output: Python is fun
print("-".join(words))       # Output: Python-is-fun
print("".join(words))        # Output: Pythonisfun
print(", ".join(["milk", "eggs", "bread"]))
# Output: milk, eggs, bread
print("-".join("ABC"))       # Output: A-B-C  (a string is a sequence too)
```

⚠️ `join()` only accepts strings: `", ".join([1, 2])` → `TypeError`.

### 8.8 Checking content: `is...()` methods

They return `True` or `False`.

| Method | True when... | `"abc123"` |
|---|---|---|
| `isdigit()` | all characters are digits | False |
| `isalpha()` | all letters | False |
| `isalnum()` | letters or digits | True |
| `isspace()` | all whitespace | False |
| `isupper()` / `islower()` | all cased letters upper/lower | False / True |
| `istitle()` | Looks Like A Title | False |

```python
print("2026".isdigit())      # Output: True
print("20.5".isdigit())      # Output: False   (the dot is not a digit)
print("-5".isdigit())        # Output: False   (the minus is not a digit)
print("Ana".isalpha())       # Output: True
print("Ana Silva".isalpha()) # Output: False   (space!)
print("".isdigit())          # Output: False   (empty -> False)
```

Real use — check user input before converting:

```python
age_text = "27"
print(age_text.isdigit())    # Output: True -> safe to do int(age_text)
```

### 8.9 Aligning: `center()`, `ljust()`, `rjust()`, `zfill()`

```python
print("Menu".center(20, "*"))   # Output: ********Menu********
print("Tea".ljust(10, ".") + "2.50")    # Output: Tea.......2.50
print("42".rjust(6))            # Output:     42
print("7".zfill(3))             # Output: 007
```

---

## 9. f-strings — formatting like a pro

Put `f` before the string; write any expression inside `{ }`.

```python
name = "Ana"
items = 3
price = 4.5
print(f"{name} bought {items} items for {items * price} euros.")
# Output: Ana bought 3 items for 13.5 euros.
print(f"{name.upper()} has {len(name)} letters")
# Output: ANA has 3 letters
```

### 9.1 Format specifiers: `{value:spec}`

After a colon you can control **how** the value looks.

**Decimals**

```python
pi = 3.14159265
print(f"{pi:.2f}")        # Output: 3.14
print(f"{pi:.4f}")        # Output: 3.1416
print(f"{2.5:.2f}")       # Output: 2.50
print(f"{7:.1f}")         # Output: 7.0
```

**Thousands separator**

```python
big = 1234567.891
print(f"{big:,}")         # Output: 1,234,567.891
print(f"{big:,.2f}")      # Output: 1,234,567.89
print(f"{1000000:_}")     # Output: 1_000_000
```

**Width and alignment** — `<` left, `>` right, `^` centre

```python
print(f"[{'Tea':<10}]")    # Output: [Tea       ]
print(f"[{'Tea':>10}]")    # Output: [       Tea]
print(f"[{'Tea':^10}]")    # Output: [   Tea    ]
print(f"[{'Tea':*^10}]")   # Output: [***Tea****]   (fill character *)
print(f"[{42:>6}]")        # Output: [    42]
print(f"[{42:06}]")        # Output: [000042]       (pad with zeros)
print(f"[{3.5:>8.2f}]")    # Output: [    3.50]     (width + decimals)
```

**Percent, sign, other bases**

```python
print(f"{0.256:.1%}")      # Output: 25.6%
print(f"{5:+}")            # Output: +5
print(f"{255:b}")          # Output: 11111111  (binary)
print(f"{255:x}")          # Output: ff        (hex)
```

**Debug with `=`** (shows the expression and its value)

```python
x = 10
print(f"{x=}")             # Output: x=10
print(f"{x * 2 = }")       # Output: x * 2 = 20
```

**Curly braces in the text** — double them:

```python
print(f"{{name}} is {name}")
# Output: {name} is Ana
```

### 9.2 Real example — a neat receipt

```python
print(f"{'Item':<12}{'Qty':>5}{'Price':>10}")
print(f"{'Coffee':<12}{2:>5}{3.5:>10.2f}")
print(f"{'Croissant':<12}{3:>5}{2.25:>10.2f}")
print("-" * 27)
print(f"{'TOTAL':<12}{'':>5}{2*3.5 + 3*2.25:>10.2f}")
# Output:
# Item          Qty     Price
# Coffee          2      3.50
# Croissant       3      2.25
# ---------------------------
# TOTAL                 13.75
```

### 9.3 Older formatting styles (you will see them in old code)

```python
name, age = "Ana", 30
print("%s is %d" % (name, age))             # oldest, C-style
print("{} is {}".format(name, age))         # .format()
print(f"{name} is {age}")                   # ✅ modern: use this
# Output (all three): Ana is 30
```

---

## 10. Concatenation (`+`) vs `join()`

```python
first = "Ana"
last = "Silva"
full = first + " " + last
print(full)                   # Output: Ana Silva
```

`+` only joins strings: `"Age: " + 30` → `TypeError`. Use `str(30)` or an f-string.

`*` repeats a string: `"ab" * 3` → `"ababab"`.

**When to use what?**

| Situation | Best tool |
|---|---|
| Joining 2–3 pieces | `+` or (better) an f-string |
| Mixing text and numbers | f-string |
| Joining many pieces (a list) | `separator.join(pieces)` |

Why is `join()` better for many pieces? Strings are immutable, so every `+` creates a
**new** string and copies everything. With thousands of pieces, `+` becomes slow.
`join()` calculates the final size once and builds the result in one step.

---

## 11. `in` and `not in` with strings

```python
sentence = "The quick brown fox"
print("quick" in sentence)       # Output: True
print("Quick" in sentence)       # Output: False   (case-sensitive)
print("quick" in sentence.lower())   # Output: True  ✅ ignore case
print("cat" not in sentence)     # Output: True
```

Real example — spam filter:

```python
email_subject = "You WON a FREE prize!!!"
print("free" in email_subject.lower())   # Output: True -> suspicious
```

---

## 12. Other useful tools

```python
print(ord("A"))           # Output: 65   character -> code number
print(chr(66))            # Output: B    code number -> character
print(min("python"))      # Output: h    smallest character
print(max("python"))      # Output: y
print(sorted("cab"))      # Output: ['a', 'b', 'c']
print("".join(sorted("cab")))   # Output: abc
print(str(3.0))           # Output: 3.0
print("ab" < "b")         # Output: True  (compared letter by letter)
```

---

## ⚠️ Common mistakes

**1. Index starts at 0, not 1**

```python
word = "Python"
print(word[1])           # ❌ 'y' — you wanted the first letter
print(word[0])           # ✅ 'P'
```

**2. Forgetting that `stop` is not included**

```python
print("Python"[0:3])     # 'Pyt' (3 characters: index 0, 1, 2), not 'Pyth'
```

**3. Trying to change a string**

```python
s = "cat"
s[0] = "b"               # ❌ TypeError
s = "b" + s[1:]          # ✅ 'bat'
```

**4. Calling a method but not saving the result**

```python
name = "  ana  "
name.strip()             # ❌ result is thrown away
name = name.strip()      # ✅
```

**5. Forgetting the brackets on a method**

```python
print("hi".upper)        # ❌ <built-in method upper of str object at 0x...>
print("hi".upper())      # ✅ HI
```

**6. Windows paths without a raw string**

```python
path = "C:\new\test.txt"     # ❌ \n and \t are escapes
path = r"C:\new\test.txt"    # ✅
```

**7. Wrong order in `join`**

```python
words = ["a", "b"]
words.join("-")              # ❌ AttributeError: 'list' object has no attribute 'join'
"-".join(words)              # ✅ 'a-b'
```

**8. Joining numbers**

```python
", ".join([1, 2, 3])         # ❌ TypeError
", ".join(["1", "2", "3"])   # ✅ '1, 2, 3'
```

**9. Forgetting the `f`**

```python
name = "Ana"
print("Hello {name}")        # ❌ Hello {name}
print(f"Hello {name}")       # ✅ Hello Ana
```

**10. Using the same quote inside an f-string expression (old Python)**

```python
# Before Python 3.12 this failed; in 3.12+ it works but is confusing:
print(f"{"x"}")
print(f"{'x'}")              # ✅ clearer: use the other quote type inside
```

---

## 📋 Cheat sheet

```python
s = "Hello World"

# --- length, index, slice ---
len(s)          # 11
s[0], s[-1]     # 'H', 'd'
s[0:5]          # 'Hello'      s[:5] same
s[6:]           # 'World'
s[-5:]          # 'World'
s[::2]          # 'HloWrd'
s[::-1]         # 'dlroW olleH'

# --- case ---
s.upper()  s.lower()  s.title()  s.capitalize()  s.swapcase()  s.casefold()

# --- whitespace ---
s.strip()  s.lstrip()  s.rstrip()  s.strip("x")
s.removeprefix("He")  s.removesuffix("ld")

# --- search ---
s.find("o")       # 4   (-1 if missing)
s.rfind("o")      # 7
s.index("o")      # 4   (ValueError if missing)
s.count("o")      # 2
s.startswith("He")  s.endswith("ld")
"World" in s      # True

# --- change (returns NEW string) ---
s.replace("World", "Python")

# --- split / join ---
"a,b,c".split(",")      # ['a', 'b', 'c']
"-".join(["a", "b"])    # 'a-b'

# --- check ---
isdigit() isalpha() isalnum() isspace() isupper() islower() istitle()

# --- align ---
"hi".center(10, "*")  "hi".ljust(10)  "hi".rjust(10)  "7".zfill(3)

# --- f-strings ---
f"{x:.2f}"     # 2 decimals          f"{x:,}"       # 1,234,567
f"{x:,.2f}"    # 1,234,567.89        f"{x:>10}"     # right, width 10
f"{x:<10}"     # left                f"{x:^10}"     # centre
f"{x:*^10}"    # centre, fill *      f"{x:05}"      # 00042
f"{x:.1%}"     # 25.6%               f"{x=}"        # x=42
```

---

## 💼 Interview questions

**Q1. Are strings mutable in Python? What does that mean in practice?**
No, strings are immutable. You can't change a character in place (`s[0] = "x"` raises
`TypeError`). All methods like `upper()` or `replace()` return a **new** string, so you must
save the result. Immutability makes strings safe to share and usable as dictionary keys.

**Q2. How do you reverse a string?**
With slicing: `s[::-1]`. A step of `-1` walks from the end to the start.
(Also possible: `"".join(reversed(s))`.)

**Q3. What is the difference between `find()` and `index()`?**
Both return the position of the first match. If nothing is found, `find()` returns `-1` while
`index()` raises `ValueError`.

**Q4. Why is `"".join(pieces)` preferred over `+=` in a loop?**
Because strings are immutable, each `+=` creates a new string and copies all characters,
which is O(n²) for many pieces. `join()` builds the result in one pass (O(n)).

**Q5. What is a raw string and when would you use it?**
A string with an `r` prefix (`r"C:\new"`) where backslashes are not treated as escape
characters. Used for Windows paths and regular expressions.

**Q6. How do you format a float to 2 decimal places with a thousands separator?**
`f"{value:,.2f}"` → for `1234567.891` gives `1,234,567.89`.

---

## ✅ Checklist before moving on

- [ ] I can create strings with `'`, `"`, triple quotes and `r"..."`
- [ ] I know the escape characters `\n`, `\t`, `\\`, `\'`, `\"`
- [ ] I can use positive and negative indexes
- [ ] I can slice with start, stop and step, and reverse with `[::-1]`
- [ ] I know strings are immutable and I always save method results
- [ ] I can use `upper/lower/title/strip/replace/find/count/startswith/endswith`
- [ ] I can `split()` a string and `join()` pieces back together
- [ ] I can check text with `isdigit()`, `isalpha()`, `isalnum()`
- [ ] I can format numbers with f-strings: `:.2f`, `:,`, `:>10`, `:^10`, `:05`, `:.1%`
- [ ] I know when to use `+` vs f-string vs `join()`
- [ ] I can use `len()` and `in`
- [ ] I ran `examples.py` and solved `exercises.py`
