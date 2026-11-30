# Week 1 Review Quiz (20 questions)

Answer on paper **first**. Don't run the code until you have written your answer.
Then check the answers at the bottom. Score: 1 point per question.

- 18–20 → Excellent, you're ready for Week 2.
- 14–17 → Good. Re-read the notes for the questions you missed.
- below 14 → Spend 30 more minutes on Days 2–6 before starting Day 8.

---

### Questions

**1.** What is the output?
```python
print("A", "B", "C", sep="")
```

**2.** What type is `x`?
```python
x = input("Age: ")   # the user types 30
```

**3.** What is the output?
```python
print(17 // 5, 17 % 5)
```

**4.** What is the output?
```python
print(2 ** 3 ** 2)
```

**5.** What is the output?
```python
print(int(7.9))
```

**6.** What is the output?
```python
print("5" + "5", 5 + 5)
```

**7.** What happens here?
```python
age = "20"
print(age + 1)
```

**8.** What is the output?
```python
word = "programming"
print(word[3:7])
```

**9.** What is the output?
```python
word = "Python"
print(word[::-1])
```

**10.** What is the output?
```python
price = 1234.5
print(f"${price:,.2f}")
```

**11.** What is the output?
```python
x = 15
if x > 10:
    print("big")
elif x > 5:
    print("medium")
else:
    print("small")
```

**12.** Which values are *falsy*? `0`, `"0"`, `""`, `" "`, `None`, `[]`, `False`

**13.** What is the output?
```python
for i in range(2, 11, 3):
    print(i, end=" ")
```

**14.** How many times is "Hi" printed?
```python
n = 10
while n > 0:
    print("Hi")
    n -= 3
```

**15.** What is the output?
```python
for i in range(5):
    if i == 3:
        break
    print(i, end=" ")
```

**16.** What is the output?
```python
for i in range(5):
    if i % 2 == 0:
        continue
    print(i, end=" ")
```

**17.** What is the output?
```python
for n in range(2, 5):
    if n == 10:
        break
else:
    print("no break")
```

**18.** What is the output?
```python
command = "stop"
match command:
    case "start" | "go":
        print("Starting")
    case "stop":
        print("Stopping")
    case _:
        print("Unknown")
```

**19.** What is the output?
```python
print("-5".isdigit(), "42".isdigit(), "4.2".isdigit())
```

**20.** Find the bug. The program should print the numbers 1 to 5.
```python
i = 1
while i <= 5:
    print(i)
```

---
---

### ✅ Answers

1. `ABC` — `sep=""` puts nothing between the items.
2. `str` — `input()` **always** returns a string.
3. `3 2` — 17 divided by 5 is 3 with remainder 2.
4. `512` — `**` is evaluated **right to left**: `3 ** 2 = 9`, then `2 ** 9 = 512`.
5. `7` — `int()` cuts off the decimal part; it does **not** round.
6. `55 10` — string `+` joins text; number `+` adds.
7. `TypeError: can only concatenate str (not "int") to str`. Fix: `int(age) + 1`.
8. `gram` — indexes 3, 4, 5, 6 (the end index 7 is not included).
9. `nohtyP` — a step of `-1` reverses the string.
10. `$1,234.50` — `,` adds a thousands separator, `.2f` gives 2 decimals.
11. `big` — only the **first** true condition runs.
12. Falsy: `0`, `""`, `None`, `[]`, `False`. (`"0"` and `" "` are non-empty strings → truthy.)
13. `2 5 8` — start at 2, step 3, stop before 11.
14. **4 times** — `n` goes 10, 7, 4, 1, then becomes -2 and the loop stops.
15. `0 1 2` — the loop stops when `i` is 3.
16. `1 3` — even numbers are skipped.
17. `no break` — the loop finished normally, so `else` runs.
18. `Stopping`
19. `False True False` — `-` and `.` are not digits.
20. `i` is never changed, so the loop runs **forever** (infinite loop). Add `i += 1` inside the loop.
