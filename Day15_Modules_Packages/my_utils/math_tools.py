"""Math helper functions (a module inside the my_utils package)."""

PI_ROUGH = 3.14   # a module-level constant: import it as math_tools.PI_ROUGH


def average(*numbers):
    """Return the average of any amount of numbers (0 if none given)."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def clamp(value, low, high):
    """Keep value between low and high.

    >>> clamp(15, 0, 10)
    10
    """
    return max(low, min(value, high))


def is_prime(n):
    """True if n is a prime number."""
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


if __name__ == "__main__":
    print("Testing math_tools...")
    print(average(2, 4, 9))
    print(clamp(15, 0, 10))
    print([n for n in range(20) if is_prime(n)])
