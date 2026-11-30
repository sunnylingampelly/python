"""
Day 17 - Exceptions, Custom Exceptions and Logging
Run: python examples.py
The log file is written to sample_data/ next to this script.
"""

import logging
import sys
import traceback
from pathlib import Path

print("\n=== 1. What exceptions look like ===")
# Each risky line is wrapped so the program keeps running.
risky_code = [
    ("10 / 0", lambda: 10 / 0),
    ('int("abc")', lambda: int("abc")),
    ("[1, 2, 3][10]", lambda: [1, 2, 3][10]),
    ('{"a": 1}["b"]', lambda: {"a": 1}["b"]),
    ('"5" + 5', lambda: "5" + 5),
    ("undefined_name", lambda: undefined_name),  # noqa: F821
]
for code, func in risky_code:
    try:
        func()
    except Exception as error:
        print(f"  {code:<16} -> {type(error).__name__}: {error}")

print("\n=== 2. Reading a traceback ===")


def get_price(prices, item):
    return prices[item]


def total_cost(cart):
    prices = {"apple": 0.5, "bread": 2.0}
    return sum(get_price(prices, item) for item in cart)


try:
    total_cost(["apple", "milk"])
except KeyError:
    # traceback.format_exc() gives the same text Python prints on a crash
    print(traceback.format_exc())
print("Read it from the BOTTOM: KeyError 'milk' in get_price, called from total_cost.")

print("\n=== 3. try / except ===")
try:
    age = int("abc")
    print("This line is skipped")
except ValueError as error:
    print("That is not a number! Details:", error)
print("Program continues")


def to_int(text, default=0):
    """EAFP-style conversion that never crashes."""
    try:
        return int(text)
    except ValueError:
        return default


print("to_int:", [to_int(t) for t in ["12", " -5 ", "abc", "3.5"]])

print("\n=== 4. Specific and multiple excepts ===")


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("  Cannot divide by zero")
    except TypeError:
        print("  Both values must be numbers")
    return None


print("10 / 4 =", safe_divide(10, 4))
safe_divide(10, 0)
safe_divide(10, "2")

records = [{"age": "30"}, {"name": "Bob"}, {"age": "old"}]
for record in records:
    try:
        print("  Age:", int(record["age"]))
    except (KeyError, ValueError) as error:   # one handler, two exception types
        print(f"  Bad record {record}: {type(error).__name__}")

print("\n=== 5. else and finally ===")
for text in ["42", "forty-two"]:
    print(f"Input {text!r}:")
    try:
        number = int(text)
    except ValueError:
        print("  except: not a number")
    else:
        print("  else: success, number * 2 =", number * 2)
    finally:
        print("  finally: always runs")


def connect_and_divide():
    print("  Connecting...")
    try:
        return 10 / 0
    finally:
        print("  Disconnecting... (finally runs even when the error goes up)")


try:
    connect_and_divide()
except ZeroDivisionError:
    print("  Caller handled the ZeroDivisionError")

print("\n=== 6. The exception hierarchy ===")
print("ZeroDivisionError parents:", [c.__name__ for c in ZeroDivisionError.__mro__])
print("FileNotFoundError is an OSError?", issubclass(FileNotFoundError, OSError))
print("KeyboardInterrupt is an Exception?", issubclass(KeyboardInterrupt, Exception))

for bad in ([1, 2], {"x": 1}):
    try:
        bad[5]
    except LookupError as error:        # parent of IndexError AND KeyError
        print("LookupError caught a", type(error).__name__)

print("\n=== 7. raise ===")


def set_age(age):
    if not isinstance(age, int):
        raise TypeError("age must be an integer")
    if age < 0 or age > 150:
        raise ValueError(f"age must be 0-150, got {age}")
    return age


for value in [25, -5, "ten"]:
    try:
        print("  Valid age:", set_age(value))
    except (ValueError, TypeError) as error:
        print(f"  {type(error).__name__}: {error}")

print("\n=== 8. Re-raise and chaining ===")


def risky_step():
    try:
        return 10 / 0
    except ZeroDivisionError:
        print("  Logging the problem, then re-raising...")
        raise                         # the same exception continues upwards


try:
    risky_step()
except ZeroDivisionError as error:
    print("  Caller received:", repr(error))


def parse_port(text):
    try:
        return int(text)
    except ValueError as error:
        raise RuntimeError(f"Config port {text!r} is broken") from error


try:
    parse_port("eighty")
except RuntimeError as error:
    print("  RuntimeError:", error)
    print("  Original cause:", repr(error.__cause__))

print("\n=== 9. Custom exceptions ===")
# Tomorrow (Day 18) explains classes. For now: this is the pattern.


class BankError(Exception):
    """Base class for all bank errors."""


class InsufficientFundsError(BankError):
    """Withdrawal bigger than the balance."""


class AccountLockedError(BankError):
    """Too many wrong PIN attempts."""


def withdraw(balance, amount, locked=False):
    if locked:
        raise AccountLockedError("Account is locked")
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise InsufficientFundsError(f"Balance {balance}, tried to withdraw {amount}")
    return balance - amount


tests = [(100, 30, False), (100, 500, False), (100, 10, True), (100, -5, False)]
for balance, amount, locked in tests:
    try:
        new_balance = withdraw(balance, amount, locked)
    except InsufficientFundsError as error:
        print("  Sorry:", error)
    except BankError as error:          # catches any other bank error
        print(f"  Bank problem ({type(error).__name__}): {error}")
    except ValueError as error:
        print("  Invalid input:", error)
    else:
        print("  New balance:", new_balance)

print("\n=== 10. Exception groups and except* ===")


def validate_form(form):
    """Collect ALL problems, then raise them together."""
    problems = []
    if not str(form.get("age", "")).isdigit():
        problems.append(ValueError("age must be a number"))
    if not isinstance(form.get("name"), str):
        problems.append(TypeError("name must be text"))
    if "@" not in form.get("email", ""):
        problems.append(ValueError("email needs @"))
    if problems:
        raise ExceptionGroup("Form has errors", problems)
    return True


try:
    validate_form({"age": "x", "name": 42, "email": "bob.mail.com"})
except* ValueError as group:
    print("  Value problems:", [str(e) for e in group.exceptions])
except* TypeError as group:
    print("  Type problems: ", [str(e) for e in group.exceptions])

print("\n=== 11. assert ===")


def average(numbers):
    assert len(numbers) > 0, "numbers must not be empty"
    return sum(numbers) / len(numbers)


print("average([2, 4]) =", average([2, 4]))
try:
    average([])
except AssertionError as error:
    print("AssertionError:", error)
print("(Remember: asserts are removed with 'python -O'. Don't validate user input with them.)")

print("\n=== 12. EAFP vs LBYL ===")
people = [{"age": "31"}, {"age": "-4"}, {}, {"age": "n/a"}]

lbyl = []
for p in people:                                  # Look Before You Leap
    if "age" in p and p["age"].isdigit():         # misses "-4"!
        lbyl.append(int(p["age"]))
    else:
        lbyl.append(0)

eafp = []
for p in people:                                  # Easier to Ask Forgiveness
    try:
        eafp.append(int(p["age"]))
    except (KeyError, ValueError):
        eafp.append(0)

print("LBYL:", lbyl)
print("EAFP:", eafp, "<- converts '-4' too (isdigit() missed it)")

print("\n=== 13. logging basics ===")
DATA = Path(__file__).parent / "sample_data"
DATA.mkdir(exist_ok=True)
log_file = DATA / "app.log"

# force=True lets us configure again in this demo (basicConfig normally works once)
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%H:%M:%S",
    handlers=[
        logging.FileHandler(log_file, mode="w", encoding="utf-8"),  # to the file
        logging.StreamHandler(sys.stdout),                          # to the screen
    ],
    force=True,
)
logger = logging.getLogger("shop")

logger.debug("Cart has %d items", 3)
logger.info("Order %s created", 1001)
logger.warning("Stock for %s is low", "mouse")
logger.error("Payment service did not answer")
logger.critical("Database is down!")

print("\n=== 14. Changing the level ===")
logger.setLevel(logging.WARNING)       # now only WARNING and above
logger.info("This INFO message is hidden")
logger.warning("This WARNING is shown")
logger.setLevel(logging.DEBUG)

print("\n=== 15. Logging exceptions ===")
try:
    total_cost(["bread", "caviar"])
except KeyError:
    logger.exception("Could not compute the total")   # ERROR + traceback

logging.shutdown()   # flush and close the log file
lines = log_file.read_text(encoding="utf-8").splitlines()
print(f"\nThe log file sample_data/app.log has {len(lines)} lines. First 3:")
for line in lines[:3]:
    print("   ", line)

print("\nAll examples finished.")
