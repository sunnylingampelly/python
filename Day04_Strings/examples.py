"""
Day 4 - Strings in Depth
Examples for every concept in notes.md.

Run it:   python examples.py
"""

# ============================================================
print("\n=== 1. Creating strings ===")
# ============================================================
single = 'Hello'
double = "Hello"
print("single == double:", single == double)
print("It's a sunny day")
print('He said "wow"')
empty = ""
print("Empty string length:", len(empty))
from_number = str(42)
print("str(42) ->", repr(from_number))   # repr() shows the quotes


# ============================================================
print("\n=== 2. Multiline strings ===")
# ============================================================
address = """Ana Silva
12 Baker Street
London"""
print(address)


# ============================================================
print("\n=== 3. Escape characters ===")
# ============================================================
print("Name:\tAna\nCity:\tRome")
print('It\'s fine')
print("She said \"hi\"")
print("Backslash: \\")
print("Caf\u00e9")


# ============================================================
print("\n=== 4. Raw strings ===")
# ============================================================
print("Normal string:", "C:\new_folder\test")    # \n and \t are escapes!
print("Raw string:   ", r"C:\new_folder\test")


# ============================================================
print("\n=== 5. len() ===")
# ============================================================
print('len("Python") =', len("Python"))
print('len("") =', len(""))
print('len("Hi there") =', len("Hi there"), "(space counts)")
password = "abc123"
print("Password long enough (8+)?", len(password) >= 8)


# ============================================================
print("\n=== 6. Indexing ===")
# ============================================================
word = "Python"
print("word[0]  =", word[0])
print("word[3]  =", word[3])
print("word[-1] =", word[-1])
print("word[-2] =", word[-2])
print("word[len(word) - 1] =", word[len(word) - 1])
# print(word[6])  -> IndexError: string index out of range


# ============================================================
print("\n=== 7. Slicing ===")
# ============================================================
print("word[0:2] =", word[0:2])
print("word[2:5] =", word[2:5])
print("word[:3]  =", word[:3])
print("word[3:]  =", word[3:])
print("word[:]   =", word[:])
print("word[-3:] =", word[-3:])
print("word[:-1] =", word[:-1])
print("word[:2] + word[2:] == word:", word[:2] + word[2:] == word)


# ============================================================
print("\n=== 8. Slicing with a step ===")
# ============================================================
digits = "0123456789"
print("digits[::2]   =", digits[::2])
print("digits[1::2]  =", digits[1::2])
print("digits[::3]   =", digits[::3])
print("digits[2:8:2] =", digits[2:8:2])
print("digits[::-1]  =", digits[::-1])
print("digits[8:2:-2] =", digits[8:2:-2])
print("Out of range slice word[2:100]:", word[2:100])
print("Empty slice word[10:20]:", repr(word[10:20]))


# ============================================================
print("\n=== 9. Real slicing examples ===")
# ============================================================
date = "2026-12-04"
year = date[:4]
month = date[5:7]
day = date[8:]
print(f"Day {day}, month {month}, year {year}")
card = "4111222233334444"
print("Card: **** **** **** " + card[-4:])
print("Is 'level' a palindrome?", "level" == "level"[::-1])


# ============================================================
print("\n=== 10. Strings are immutable ===")
# ============================================================
name = "jane"
# name[0] = "J"   -> TypeError: 'str' object does not support item assignment
name = "J" + name[1:]          # build a NEW string
print(name)
city = "paris"
city.upper()                   # result thrown away!
print("Without saving:", city)
city = city.upper()            # save the result
print("After saving:", city)


# ============================================================
print("\n=== 11. Changing case ===")
# ============================================================
s = "hello World"
print("upper:     ", s.upper())
print("lower:     ", s.lower())
print("title:     ", s.title())
print("capitalize:", s.capitalize())
print("swapcase:  ", s.swapcase())
print("casefold:  ", "Strasse".casefold())
answer = "YeS"
print("Answer is yes?", answer.lower() == "yes")


# ============================================================
print("\n=== 12. strip(), lstrip(), rstrip() ===")
# ============================================================
raw = "   ana@mail.com  \n"
print(f"[{raw.strip()}]")
print(f"[{raw.lstrip()}]".replace("\n", "\\n"))
print(f"[{raw.rstrip()}]")
print("xxhixx".strip("x"))
print("Mr. Smith".removeprefix("Mr. "))
print("report.pdf".removesuffix(".pdf"))


# ============================================================
print("\n=== 13. Searching ===")
# ============================================================
text = "banana"
print('find("an")  =', text.find("an"))
print('rfind("an") =', text.rfind("an"))
print('find("x")   =', text.find("x"))
print('index("n")  =', text.index("n"))
# text.index("x")  -> ValueError: substring not found
print('count("a")  =', text.count("a"))
file_name = "photo.jpg"
print("ends with .jpg?", file_name.endswith(".jpg"))
print("starts with img?", file_name.startswith("img"))
print("is an image?", file_name.endswith((".jpg", ".png")))


# ============================================================
print("\n=== 14. replace() ===")
# ============================================================
msg = "I like cats. cats are cute."
print(msg.replace("cats", "dogs"))
print(msg.replace("cats", "dogs", 1))
phone = "555-123-4567"
print(phone.replace("-", ""))


# ============================================================
print("\n=== 15. split() ===")
# ============================================================
sentence = "Python is   really fun"
print(sentence.split())                 # any amount of spaces
csv_line = "Ana,25,Lisbon"
print(csv_line.split(","))
person, age, home = csv_line.split(",")  # unpack into 3 variables
print(person, age, home)
print("a-b-c-d".split("-", 1))
print("line1\nline2".splitlines())
print("Words in sentence:", len(sentence.split()))


# ============================================================
print("\n=== 16. join() ===")
# ============================================================
words = ["Python", "is", "fun"]
print(" ".join(words))
print("-".join(words))
print("".join(words))
print(", ".join(["milk", "eggs", "bread"]))
print("-".join("ABC"))
# ", ".join([1, 2])  -> TypeError (only strings!)


# ============================================================
print("\n=== 17. is...() checks ===")
# ============================================================
print('"2026".isdigit()      ', "2026".isdigit())
print('"20.5".isdigit()      ', "20.5".isdigit())
print('"-5".isdigit()        ', "-5".isdigit())
print('"Ana".isalpha()       ', "Ana".isalpha())
print('"Ana Silva".isalpha() ', "Ana Silva".isalpha())
print('"abc123".isalnum()    ', "abc123".isalnum())
print('"   ".isspace()       ', "   ".isspace())
print('"HELLO".isupper()     ', "HELLO".isupper())
print('"hello".islower()     ', "hello".islower())
print('"Hello World".istitle()', "Hello World".istitle())
print('"".isdigit()          ', "".isdigit())
age_text = "27"
print("Safe to convert?", age_text.isdigit(), "->", int(age_text) + 1)


# ============================================================
print("\n=== 18. Aligning ===")
# ============================================================
print("Menu".center(20, "*"))
print("Tea".ljust(10, ".") + "2.50")
print("Coffee".ljust(10, ".") + "3.10")
print("[" + "42".rjust(6) + "]")
print("7".zfill(3))


# ============================================================
print("\n=== 19. f-strings basics ===")
# ============================================================
customer = "Ana"
items = 3
price = 4.5
print(f"{customer} bought {items} items for {items * price} euros.")
print(f"{customer.upper()} has {len(customer)} letters")


# ============================================================
print("\n=== 20. f-string format specifiers ===")
# ============================================================
pi = 3.14159265
print(f"{pi:.2f}")
print(f"{pi:.4f}")
print(f"{2.5:.2f}")
print(f"{7:.1f}")

big = 1234567.891
print(f"{big:,}")
print(f"{big:,.2f}")
print(f"{1000000:_}")

print(f"[{'Tea':<10}]")
print(f"[{'Tea':>10}]")
print(f"[{'Tea':^10}]")
print(f"[{'Tea':*^10}]")
print(f"[{42:>6}]")
print(f"[{42:06}]")
print(f"[{3.5:>8.2f}]")

print(f"{0.256:.1%}")
print(f"{5:+}")
print(f"{255:b}")
print(f"{255:x}")

x = 10
print(f"{x=}")
print(f"{x * 2 = }")
print(f"{{name}} is {customer}")


# ============================================================
print("\n=== 21. Real example: a neat receipt ===")
# ============================================================
print(f"{'Item':<12}{'Qty':>5}{'Price':>10}")
print(f"{'Coffee':<12}{2:>5}{3.5:>10.2f}")
print(f"{'Croissant':<12}{3:>5}{2.25:>10.2f}")
print("-" * 27)
print(f"{'TOTAL':<12}{'':>5}{2 * 3.5 + 3 * 2.25:>10.2f}")


# ============================================================
print("\n=== 22. Older formatting styles ===")
# ============================================================
n, a = "Ana", 30
print("%s is %d" % (n, a))
print("{} is {}".format(n, a))
print(f"{n} is {a}")


# ============================================================
print("\n=== 23. Concatenation vs join ===")
# ============================================================
first = "Ana"
last = "Silva"
print(first + " " + last)           # + for a few pieces
print(f"{first} {last}")            # f-string: even clearer
print("ab" * 3)                     # repeat
# print("Age: " + 30)  -> TypeError
print("Age: " + str(30))
parts = ["2026", "12", "04"]
print("/".join(parts))              # join for many pieces


# ============================================================
print("\n=== 24. in and not in ===")
# ============================================================
sentence = "The quick brown fox"
print('"quick" in sentence:', "quick" in sentence)
print('"Quick" in sentence:', "Quick" in sentence)
print('"quick" in sentence.lower():', "quick" in sentence.lower())
print('"cat" not in sentence:', "cat" not in sentence)
email_subject = "You WON a FREE prize!!!"
print("Spam suspected:", "free" in email_subject.lower())


# ============================================================
print("\n=== 25. ord, chr, min, max, sorted ===")
# ============================================================
print('ord("A") =', ord("A"))
print("chr(66) =", chr(66))
print('min("python") =', min("python"))
print('max("python") =', max("python"))
print('sorted("cab") =', sorted("cab"))
print('"".join(sorted("cab")) =', "".join(sorted("cab")))


# ============================================================
print("\n=== 26. Putting it together: clean a messy name ===")
# ============================================================
messy = "   mARIA   da   SILVA  "
clean = " ".join(messy.split()).title()     # split() removes extra spaces
print(f"Before: [{messy}]")
print(f"After:  [{clean}]")
initials = clean.split()[0][0] + clean.split()[-1][0]
print("Initials:", initials)

print("\nEnd of Day 4 examples.")
