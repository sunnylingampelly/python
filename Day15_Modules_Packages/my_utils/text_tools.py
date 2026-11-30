"""Text helper functions (a module inside the my_utils package)."""


def slugify(text):
    """Turn a title into a URL-friendly 'slug'.

    >>> slugify("Hello World, Python!")
    'hello-world-python'
    """
    cleaned = "".join(ch.lower() if ch.isalnum() else " " for ch in text)
    return "-".join(cleaned.split())


def word_count(text):
    """Return a dict {word: how many times it appears} (lowercase)."""
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def is_palindrome(text):
    """True if text reads the same backwards (ignores case and spaces)."""
    letters = [ch.lower() for ch in text if ch.isalnum()]
    return letters == letters[::-1]


# This block runs ONLY when you run this file directly:
#     python my_utils/text_tools.py
# It does NOT run when another file imports this module.
if __name__ == "__main__":
    print("Testing text_tools...")
    print(slugify("Hello World, Python!"))
    print(word_count("the cat and the hat"))
    print(is_palindrome("Never odd or even"))
