"""
my_utils - a tiny example package for Day 15.

This __init__.py file runs ONCE, the first time the package is imported.
It marks the folder as a package and decides what is easy to import.

Because of the lines below, users can write:
    from my_utils import slugify, average
instead of the longer:
    from my_utils.text_tools import slugify
"""

from .text_tools import slugify, word_count, is_palindrome
from .math_tools import average, clamp, is_prime

__version__ = "1.0.0"

# __all__ lists the names that "from my_utils import *" will import
__all__ = ["slugify", "word_count", "is_palindrome", "average", "clamp", "is_prime"]
