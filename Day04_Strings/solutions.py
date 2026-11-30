"""
Day 4 - Solutions
"""

# ------------------------------------------------------------
print("\n--- Exercise 1 ---")
word = "Programming"
print("First:", word[0])
print("Last:", word[-1])        # -1 is always the last character
print("Length:", len(word))

# ------------------------------------------------------------
print("\n--- Exercise 2 ---")
text = "Hello, Python World"
print(text[:5])          # index 0..4
print(text[7:13])        # "Python" starts at index 7
print(text[-5:])         # last 5 characters
print(text[::-1])        # step -1 = reversed

# ------------------------------------------------------------
print("\n--- Exercise 3 ---")
raw_email = "   John.Smith@Example.COM  "
email = raw_email.strip().lower()   # methods can be chained
print(f"[{email}]")

# ------------------------------------------------------------
print("\n--- Exercise 4 ---")
sentence = "She sells sea shells by the sea shore"
print("s:", sentence.count("s"))         # count is case-sensitive: "S" not counted
print("sea:", sentence.count("sea"))
print("shells at:", sentence.find("shells"))

# ------------------------------------------------------------
print("\n--- Exercise 5 ---")
item = "Headphones"
price = 1249.5
print(f"{item} cost ${price:,.2f}")      # , = thousands, .2f = 2 decimals

# ------------------------------------------------------------
print("\n--- Exercise 6 ---")
name = "jOHN"
fixed = name[0].upper() + name[1:].lower()   # first letter up, rest down
print(fixed)

# ------------------------------------------------------------
print("\n--- Exercise 7 ---")
line = "Priya;Sharma;29;Mumbai"
first, last, age_text, city = line.split(";")   # 4 pieces -> 4 variables
print(f"{first} {last} ({age_text}) lives in {city}.")
print(f"Next year {first} will be {int(age_text) + 1}.")   # split gives strings!

# ------------------------------------------------------------
print("\n--- Exercise 8 ---")
title = "  10 Tips For Learning Python FAST  "
slug = "-".join(title.lower().split())   # split() also removes outer spaces
print(slug)

# ------------------------------------------------------------
print("\n--- Exercise 9 ---")
email = "alexander@gmail.com"
at = email.find("@")                 # position of "@"
hidden = email[:2] + "***" + email[at:]
print(hidden)
# Another way with split:
user, domain = email.split("@")
print(user[:2] + "***@" + domain)

# ------------------------------------------------------------
print("\n--- Exercise 10 ---")
phrase = "Never odd or even"
cleaned = phrase.replace(" ", "").lower()    # "neveroddoreven"
is_palindrome = cleaned == cleaned[::-1]
print(f"'{phrase}' is a palindrome: {is_palindrome}")

# ------------------------------------------------------------
print("\n--- Exercise 11 ---")
qty1, price1 = 3, 2.75
qty2, price2 = 10, 0.60
qty3, price3 = 1, 34.99
line1 = qty1 * price1
line2 = qty2 * price2
line3 = qty3 * price3
total = line1 + line2 + line3

print(f"{' STATIONERY ':=^30}")                       # centred, filled with =
print(f"{'Notebook':<15}{qty1:>5}{line1:>10.2f}")
print(f"{'Pen':<15}{qty2:>5}{line2:>10.2f}")
print(f"{'Backpack':<15}{qty3:>5}{line3:>10.2f}")
print("-" * 30)
print(f"{'TOTAL':<20}{total:>10,.2f}")                # 15 + 5 = 20

# ------------------------------------------------------------
print("\n--- Exercise 12 ---")
password = "Sunny2026day"
length = len(password)
print(f"Length: {length} (8+? {length >= 8})")
print("Only letters/digits:", password.isalnum())
# If it is alphanumeric but NOT only letters, it must contain a digit.
print("Has a digit:", password.isalnum() and not password.isalpha())
print("Mixed case:", not password.islower() and not password.isupper())
masked = password[0] + "*" * (length - 2) + password[-1]
print("Masked:", masked)
