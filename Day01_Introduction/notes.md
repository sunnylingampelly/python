# Day 1 — Introduction to Python

**Date:** Tuesday 1 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Understand what Python is and where people use it
- Check that Python is installed and set up VS Code
- Know the difference between the **REPL** and a **script**
- Understand how Python runs your code (the **interpreter**)
- Use `print()` well, including `sep` and `end`
- Write comments
- Understand **indentation** (spaces at the start of a line)
- Read error messages without fear
- Read the **Zen of Python**

---

## 1. What is Python?

Python is a **programming language**. A programming language is a way to give
instructions to a computer, in a form that both humans and computers can read.

Python was created by **Guido van Rossum** and first released in **1991**.
The name comes from the British comedy show *Monty Python*, not from the snake.

Why do so many people like Python?

| Reason | What it means for you |
|---|---|
| Easy to read | Python code looks almost like English |
| Short code | You write fewer lines than in Java or C++ |
| Huge standard library | Many tools are already included ("batteries included") |
| Big community | Every question you have is probably already answered online |
| Free and open source | Anyone can use it, for any purpose |
| Runs everywhere | Windows, macOS, Linux, even small devices like Raspberry Pi |

> **Analogy:** If programming languages were cars, C would be a racing car
> (very fast, but hard to drive), and Python would be a comfortable family car
> (easy to drive, gets you almost anywhere).

### Where is Python used?

- **Web development** — Instagram, Pinterest and parts of YouTube use Python (frameworks: Django, Flask, FastAPI)
- **Data science and analysis** — Pandas, NumPy, Matplotlib
- **Artificial intelligence and machine learning** — PyTorch, TensorFlow, scikit-learn
- **Automation and scripting** — renaming 1,000 files, sending reports by e-mail, filling spreadsheets
- **Web scraping** — collecting data from websites
- **Testing and DevOps** — automating servers and deployments
- **Science and education** — NASA, universities, schools
- **Games and desktop apps** — small games with Pygame, tools with Tkinter

A small example. This is a complete Python program:

```python
print("Hello, World!")
# Output: Hello, World!
```

The same program in Java needs 5 lines and a class. Python keeps simple things simple.

---

## 2. Installing and checking Python

Python 3.14 is already installed on your computer. Let's check it.

1. Open **PowerShell** (press the Windows key, type `PowerShell`, press Enter).
2. Type:

```
python --version
```

You should see something like:

```
Python 3.14.5
```

If you see an error like `'python' is not recognized`, Python is not on your **PATH**
(the list of folders where Windows looks for programs). Fix: re-run the Python installer,
choose **Modify**, and tick **"Add Python to environment variables"**.

> **Tip:** On Windows you can also use the `py` launcher: `py --version`.

### Python 2 vs Python 3

Python 2 is dead (support ended in 2020). Always use **Python 3**. If you see old
tutorials with `print "hello"` (no brackets), that is Python 2 code and will not work.

---

## 3. Setting up VS Code

VS Code is a free code **editor** from Microsoft. It helps you write code with colours,
auto-complete and error hints.

1. Install VS Code from https://code.visualstudio.com
2. Open VS Code → click the **Extensions** icon on the left (four squares) →
   search **"Python"** → install the one from **Microsoft**.
3. Open your course folder: **File → Open Folder… → `c:\python\30-days-python`**
4. Open the terminal inside VS Code: press **`` Ctrl+` ``** (the key under Esc).
5. Choose the interpreter: press **Ctrl+Shift+P** → type **"Python: Select Interpreter"** →
   choose Python 3.14.

Useful settings and shortcuts:

| Shortcut | What it does |
|---|---|
| `` Ctrl+` `` | Open / close the terminal |
| `Ctrl+S` | Save the file |
| `Ctrl+/` | Comment / uncomment the selected lines |
| `Ctrl+Shift+P` | Command palette (search any command) |
| `F5` or ▷ button | Run the current Python file |
| `Alt+↑ / Alt+↓` | Move a line up / down |

> **Tip:** Turn on **File → Auto Save** so you never run an old version of your file.

---

## 4. REPL vs script

There are two ways to run Python code.

### 4.1 The REPL (interactive mode)

REPL means **Read – Evaluate – Print – Loop**. Python reads one line, runs it,
prints the result, and waits for the next line.

Start it by typing `python` in the terminal:

```
PS C:\python> python
Python 3.14.5 ...
>>> 2 + 3
5
>>> "hi" * 3
'hihihi'
>>> exit()
```

The `>>>` is the **prompt**. It means "Python is waiting for you".

> **Analogy:** The REPL is like a **calculator** — you type something and see the
> answer immediately. Great for quick tests and experiments.

Note: in the REPL, the value of an expression is shown automatically. In a script it is NOT —
you must use `print()`.

### 4.2 A script (a `.py` file)

A **script** is a text file that ends with `.py`. You write many lines, save the
file, then run it all at once:

```
python examples.py
```

> **Analogy:** A script is like a **recipe** written on paper. You write all the
> steps first, then someone follows them from top to bottom.

| REPL | Script |
|---|---|
| One line at a time | Many lines at once |
| Result shown automatically | Need `print()` to show results |
| Lost when you close it | Saved in a file, can run again |
| Good for testing ideas | Good for real programs |

---

## 5. How Python runs your code (the interpreter)

A computer's processor only understands **machine code** (ones and zeros).
Your Python code must be translated.

The program that does this is called the **interpreter**. When you type
`python hello.py`, this happens:

```
hello.py  (your source code, text)
   │
   ▼  1. Python reads the file and checks the grammar (syntax)
bytecode  (simple instructions, sometimes saved in __pycache__ folders as .pyc files)
   │
   ▼  2. The Python Virtual Machine (PVM) runs the bytecode, line by line
Result on your screen
```

Important things to remember:

1. Python runs your code **from top to bottom**, one statement after another.
2. If there is a **syntax error** (bad grammar) anywhere in the file, **nothing runs** —
   Python checks the whole file first.
3. If there is a **runtime error** (for example dividing by zero) on line 10,
   lines 1–9 still run, then the program stops at line 10.

> **Analogy:** An interpreter is like a **human interpreter** at a meeting who
> translates sentence by sentence, while a **compiler** (used by C/C++) is like a
> translator who translates the whole book first and then gives it to you.

```python
print("Line 1")
print("Line 2")
print(10 / 0)       # runtime error here
print("Line 4")     # never runs
# Output:
# Line 1
# Line 2
# ZeroDivisionError: division by zero
```

The standard Python interpreter is called **CPython** (because it is written in C).
That is the one you installed.

---

## 6. `print()` — showing output

`print()` is a **function**. A function is a named tool that does a job. You "call" it
by writing its name followed by round brackets `()`. What you put inside the brackets
are called **arguments**.

### 6.1 Basics

```python
print("Hello, Python!")
# Output: Hello, Python!

print(42)
# Output: 42

print(3.5 + 1.5)
# Output: 5.0

print()             # empty print = an empty line
# Output: (a blank line)
```

Text must be inside quotes. Single `'...'` and double `"..."` quotes are the same:

```python
print('I love Python')
print("I love Python")
# Output: I love Python   (both lines)

print("It's sunny")     # use double quotes when the text contains '
# Output: It's sunny
```

### 6.2 Printing several things

Separate values with commas. `print()` puts a **space** between them by default:

```python
print("Apples:", 5, "Price:", 1.2)
# Output: Apples: 5 Price: 1.2
```

### 6.3 The `sep` argument (separator)

`sep` controls what goes **between** the values. Default is a space `" "`.

```python
print("2026", "12", "01", sep="-")
# Output: 2026-12-01

print("a", "b", "c", sep="")
# Output: abc

print("home", "user", "docs", sep="/")
# Output: home/user/docs

print("Milk", "Bread", "Eggs", sep=" | ")
# Output: Milk | Bread | Eggs
```

### 6.4 The `end` argument

`end` controls what is printed **at the end**. Default is a new line `"\n"`,
which is why every `print()` starts a new line.

```python
print("Loading", end="")
print("...", end="")
print(" done!")
# Output: Loading... done!

print("Tea", end=" & ")
print("Biscuits")
# Output: Tea & Biscuits
```

### 6.5 Special characters

| Code | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Tab (a big space, good for columns) |
| `\\` | A real backslash |
| `\"` | A double quote inside a "..." string |

```python
print("Line one\nLine two")
# Output:
# Line one
# Line two

print("Name\tAge")
print("Ana\t25")
# Output:
# Name    Age
# Ana     25
```

### 6.6 Math inside print

```python
print(10 + 5)      # Output: 15
print(10 * 5)      # Output: 50
print("10 + 5")    # Output: 10 + 5   (in quotes = just text!)
```

### 6.7 A real-world example: a simple receipt

```python
print("=" * 25)
print("     CORNER SHOP")
print("=" * 25)
print("Milk", "1.20", sep="\t\t")
print("Bread", "2.50", sep="\t\t")
print("-" * 25)
print("TOTAL", 1.20 + 2.50, sep="\t\t")
# Output:
# =========================
#      CORNER SHOP
# =========================
# Milk            1.20
# Bread           2.50
# -------------------------
# TOTAL           3.7
```

`"=" * 25` repeats the text 25 times — a quick way to draw a line.

---

## 7. Comments

A **comment** is a note for humans. Python **ignores** it completely.
A comment starts with `#` and goes to the end of the line.

```python
# This is a full-line comment
print("Hi")   # This is an inline comment (after code)
# Output: Hi

# print("This will not run")
```

### Why write comments?

- Explain **why** you did something (the code already shows **what**)
- Leave notes for your future self (you will forget in 2 weeks!)
- Temporarily turn off code while testing (`Ctrl+/` in VS Code)

### Multi-line notes

Python has no special multi-line comment. Use several `#` lines:

```python
# This program prints a shopping receipt.
# Author: me
# Date: 1 Dec 2026
```

You will also see **triple-quoted strings** `"""..."""` used as notes at the top of
a file. These are called **docstrings** (you'll learn more on Day 11):

```python
"""
Day 1 examples.
This file shows how print() works.
"""
```

### Good vs bad comments

```python
# Bad: repeats the code
x = 5   # set x to 5

# Good: explains why
tax_rate = 0.2   # 20% VAT in the UK
```

---

## 8. Indentation

**Indentation** means the spaces at the beginning of a line.
In most languages it is just for looks. In **Python it is part of the grammar**.

Python uses indentation to show which lines belong to a **block** (a group of lines).
You'll use blocks a lot from Day 5 (`if`) and Day 6 (loops). A small preview:

```python
age = 20
if age >= 18:
    print("You are an adult")     # indented = inside the if block
    print("You can vote")         # also inside
print("Done")                     # not indented = outside
# Output:
# You are an adult
# You can vote
# Done
```

Rules:

1. Top-level code must start at the **very beginning** of the line (no spaces).
2. A line ending with `:` starts a block. The next lines must be indented.
3. Use **4 spaces** per level (VS Code inserts 4 spaces when you press Tab).
4. All lines in the same block must have the **same** indentation.
5. **Never mix tabs and spaces.**

```python
    print("hello")   # ❌ IndentationError: unexpected indent
print("hello")       # ✅
```

> **Analogy:** Indentation is like the **outline of a book**: chapter titles on the
> left, and the sections inside each chapter moved a little to the right.

---

## 9. Errors and reading error messages

Errors are **normal**. Every programmer sees errors all day. An error message is
not Python being angry — it's Python **helping you** find the problem.

### 9.1 Syntax errors

A **syntax error** means the code breaks Python's grammar rules. Python finds them
**before** running anything.

```python
print("Hello"
```

```
  File "test.py", line 1
    print("Hello"
         ^
SyntaxError: '(' was never closed
```

Other common syntax errors:

```python
print("Hello)          # SyntaxError: unterminated string literal
Print("Hello")         # NameError: name 'Print' is not defined (Python is case-sensitive!)
print "Hello"          # SyntaxError: Missing parentheses in call to 'print'
```

### 9.2 Runtime errors (exceptions)

The grammar is fine, but something goes wrong **while running**:

```python
print(10 / 0)          # ZeroDivisionError: division by zero
print(score)           # NameError: name 'score' is not defined
print("Age: " + 25)    # TypeError: can only concatenate str (not "int") to str
```

### 9.3 How to read an error message (the "traceback")

```
Traceback (most recent call last):
  File "C:\python\test.py", line 3, in <module>
    print(total)
          ^^^^^
NameError: name 'total' is not defined
```

Read it **from the bottom up**:

1. **Last line** = the error **type** (`NameError`) and a **message** (what's wrong).
2. **Line above** = the exact code that failed, with `^^^^` pointing at the problem.
3. **`File ... line 3`** = which file and which line number.

Then go to that line and look carefully. Sometimes the real mistake is on the line
**before** (for example a missing `)` on line 2 shows an error on line 3).

| Error | Usual cause |
|---|---|
| `SyntaxError` | Missing bracket, quote or colon; typo in a keyword |
| `IndentationError` | Wrong spaces at the start of a line |
| `NameError` | Using a name that doesn't exist (typo, wrong case, not created yet) |
| `TypeError` | Mixing types the wrong way (text + number) |
| `ZeroDivisionError` | Dividing by zero |

> **Tip:** Copy the last line of the error and search for it online. You'll
> almost always find the answer.

---

## 10. The Zen of Python

The Zen of Python is a short poem of 19 rules about writing good Python code.
Python has it built in. Type this in the REPL:

```python
import this
```

Some of the most important lines:

| Line | Simple meaning |
|---|---|
| Beautiful is better than ugly. | Write neat, nice-looking code |
| Explicit is better than implicit. | Make things clear; don't hide what happens |
| Simple is better than complex. | Choose the simple solution |
| Readability counts. | Code is read more often than it is written |
| Errors should never pass silently. | Don't hide problems |
| There should be one-- and preferably only one --obvious way to do it. | Prefer the standard way |
| If the implementation is hard to explain, it's a bad idea. | If you can't explain it, rewrite it |

`import` loads a **module** (a file of ready-made Python code). You'll learn more about
modules on Day 3 (`math`) and Day 15.

---

## ⚠️ Common mistakes

**1. Forgetting quotes around text**

```python
print(Hello)        # ❌ NameError: name 'Hello' is not defined
print("Hello")      # ✅ Output: Hello
```

**2. Wrong capital letters** — Python is **case-sensitive**

```python
Print("Hi")         # ❌ NameError: name 'Print' is not defined
print("Hi")         # ✅
```

**3. Mismatched quotes or brackets**

```python
print("Hi')         # ❌ SyntaxError: unterminated string literal
print("Hi"))        # ❌ SyntaxError: unmatched ')'
print("Hi")         # ✅
```

**4. Unexpected indentation**

```python
 print("Hi")        # ❌ IndentationError: unexpected indent (one space at start)
print("Hi")         # ✅
```

**5. Adding text and numbers**

```python
print("Total: " + 10)    # ❌ TypeError
print("Total:", 10)      # ✅ Output: Total: 10
```

**6. Expecting the REPL behaviour in a script**

```python
# In a script this line shows NOTHING:
5 + 5
# ✅ You must print it:
print(5 + 5)        # Output: 10
```

**7. Using smart quotes copied from Word / websites**

```python
print(“Hello”)      # ❌ SyntaxError: invalid character '“'
print("Hello")      # ✅ use normal keyboard quotes
```

**8. Running the wrong folder**

```
python examples.py
# ❌ can't open file '...examples.py': No such file or directory
# ✅ First move into the right folder:
cd c:\python\30-days-python\Day01_Introduction
python examples.py
```

---

## 📋 Cheat sheet

```python
# ---------- terminal ----------
# python --version          check Python
# python                    start the REPL   (exit() to leave)
# python file.py            run a script
# cd folder                 move into a folder

# ---------- print ----------
print("text")               # text
print(5 + 3)                # 8
print("a", "b")             # a b        (default sep=" ")
print("a", "b", sep="-")    # a-b
print("a", end="")          # no new line at the end
print()                     # empty line
print("=" * 20)             # ====================

# ---------- escape characters ----------
# \n new line   \t tab   \\ backslash   \" quote   \' quote

# ---------- comments ----------
# single line comment
x = 1  # inline comment

# ---------- indentation ----------
# 4 spaces per level, block starts after a line ending with ':'

# ---------- Zen ----------
import this
```

| Error | Meaning |
|---|---|
| `SyntaxError` | Grammar is wrong — nothing ran |
| `IndentationError` | Spaces at start of line are wrong |
| `NameError` | Unknown name (typo? missing quotes?) |
| `TypeError` | Wrong type combination |
| `ZeroDivisionError` | Divided by 0 |

---

## 💼 Interview questions

**Q1. What is Python? Is it compiled or interpreted?**
Python is a high-level, general-purpose, dynamically typed programming language. It is
usually called **interpreted**: CPython first compiles source code to **bytecode**, and then
the Python Virtual Machine interprets that bytecode. So technically it's both, but you don't
need a separate compile step.

**Q2. What is the difference between the REPL and running a script?**
The REPL runs one statement at a time and shows the value of each expression automatically.
A script is a `.py` file that runs from top to bottom; you need `print()` to show output.

**Q3. Why is indentation important in Python?**
Python uses indentation to define blocks of code (for `if`, loops, functions, classes).
Other languages use `{ }`. Wrong indentation causes an `IndentationError` or a logic bug.
PEP 8 (the Python style guide) recommends 4 spaces.

**Q4. What do the `sep` and `end` parameters of `print()` do?**
`sep` is the string placed between multiple values (default `" "`). `end` is the string
printed after the last value (default `"\n"`, a new line).

**Q5. What is the difference between a syntax error and a runtime error?**
A syntax error breaks the grammar rules and is found before any code runs. A runtime error
(exception) happens while the program runs, for example `ZeroDivisionError`; the lines before
it have already run.

**Q6. What is PEP 8 and what is the Zen of Python?**
PEP 8 is the official **style guide** for Python code (naming, spaces, line length). The Zen of
Python (PEP 20, shown with `import this`) is a list of guiding principles like "Readability
counts" and "Simple is better than complex".

---

## ✅ Checklist before moving on

- [ ] I can explain what Python is and name 3 places it's used
- [ ] `python --version` works in my terminal
- [ ] VS Code has the Python extension and I can run a file with it
- [ ] I opened the REPL, typed some maths, and left with `exit()`
- [ ] I can explain REPL vs script in my own words
- [ ] I know Python runs top to bottom, and that a syntax error stops everything
- [ ] I can use `print()` with `sep` and `end`
- [ ] I know `\n` and `\t`
- [ ] I can write comments, and turn code on/off with `Ctrl+/`
- [ ] I know indentation is 4 spaces and is part of Python's grammar
- [ ] I can read an error message from the bottom up
- [ ] I ran `import this` and read the Zen of Python
- [ ] I ran `examples.py` and solved `exercises.py`
