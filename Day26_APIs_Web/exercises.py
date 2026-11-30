"""
Day 26 - Exercises: APIs and the web
Write your code inside each function (replace `pass`).
Run:  python exercises.py
The file runs without errors even before you solve anything (results show None).
Most exercises work OFFLINE (they use sample data). Exercises 5 and 12 use the
internet; write them so they return None / fall back nicely when offline.
Use only the standard library (urllib, json, csv, html.parser).
Solutions: solutions.py
"""

import csv
import json
import os
import tempfile
import time
import urllib.request
from collections.abc import Callable, Iterator
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode

BASE = "https://jsonplaceholder.typicode.com"
HEADERS = {"User-Agent": "day26-python-course/1.0"}


# ---------------------------------------------------------------------------
# Exercise 1 (Easy) - Build a URL with query parameters
# Join base + path and add the params as a safe query string (use urlencode).
# If params is empty, do not add "?".
#   build_url("https://api.example.com", "/search", {"q": "red shoes", "page": 2})
#   Expected: 'https://api.example.com/search?q=red+shoes&page=2'
#   build_url("https://api.example.com", "/users", {})
#   Expected: 'https://api.example.com/users'
# ---------------------------------------------------------------------------
def build_url(base: str, path: str, params: dict) -> str:
    pass


# ---------------------------------------------------------------------------
# Exercise 2 (Easy) - Status code family
# Return "success" (2xx), "redirect" (3xx), "client error" (4xx),
# "server error" (5xx) or "unknown" for anything else.
#   [status_family(c) for c in (200, 201, 301, 404, 429, 503, 99)]
#   Expected: ['success', 'success', 'redirect', 'client error', 'client error',
#              'server error', 'unknown']
# ---------------------------------------------------------------------------
def status_family(code: int) -> str:
    pass


# ---------------------------------------------------------------------------
# Exercise 3 (Easy) - Read nested JSON
# The text is a JSON user like the one from /users/1. Return
# "<name> <<email>> lives in <city>".
#   Expected: 'Leanne Graham <Sincere@april.biz> lives in Gwenborough'
# ---------------------------------------------------------------------------
USER_JSON = """{"id": 1, "name": "Leanne Graham", "email": "Sincere@april.biz",
 "address": {"street": "Kulas Light", "city": "Gwenborough", "geo": {"lat": "-37.3159"}}}"""


def describe_user(json_text: str) -> str:
    pass


# ---------------------------------------------------------------------------
# Exercise 4 (Easy) - Read an API key safely
# Return the value of the environment variable `name`.
# If it is missing, raise RuntimeError with the message:
#   "Missing <name>. In PowerShell run: $env:<name> = 'your-key'"
#   get_api_key("PATH")             -> (some long string, we print only True)
#   get_api_key("NO_SUCH_KEY_123")  -> RuntimeError: Missing NO_SUCH_KEY_123. In PowerShell run: ...
# ---------------------------------------------------------------------------
def get_api_key(name: str) -> str:
    pass


# ---------------------------------------------------------------------------
# Exercise 5 (Medium, needs internet) - Fetch one todo with urllib
# GET {BASE}/todos/<todo_id> with a timeout of 10 seconds and the HEADERS.
# Return the dict. Return None if the server answers with an HTTP error
# (e.g. 404) or if there is no internet.
#   fetch_todo(1)    -> {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}
#   fetch_todo(9999) -> None   (404)
# ---------------------------------------------------------------------------
def fetch_todo(todo_id: int) -> dict | None:
    pass


# ---------------------------------------------------------------------------
# Exercise 6 (Medium) - Process API data
# Given a list of todos (dicts with userId and completed), return a dict
# {userId: percentage_completed} rounded to 1 decimal, sorted by userId.
#   Expected for SAMPLE_TODOS: {1: 66.7, 2: 0.0, 3: 100.0}
# ---------------------------------------------------------------------------
SAMPLE_TODOS = [
    {"userId": 1, "id": 1, "completed": True},
    {"userId": 1, "id": 2, "completed": False},
    {"userId": 3, "id": 3, "completed": True},
    {"userId": 2, "id": 4, "completed": False},
    {"userId": 1, "id": 5, "completed": True},
]


def completion_rates(todos: list[dict]) -> dict[int, float]:
    pass


# ---------------------------------------------------------------------------
# Exercise 7 (Medium) - Pagination generator
# `fetch_page(page)` returns a list of items for that page number (starting at 1),
# and an EMPTY list when there is no more data. Write a generator that yields
# every item from every page, stopping at the first empty page.
#   list(paginate(fake_fetch_page)) -> ['a', 'b', 'c', 'd', 'e']
# ---------------------------------------------------------------------------
FAKE_PAGES = {1: ["a", "b"], 2: ["c", "d"], 3: ["e"]}


def fake_fetch_page(page: int) -> list:
    return FAKE_PAGES.get(page, [])


def paginate(fetch_page: Callable[[int], list]) -> Iterator:
    pass


# ---------------------------------------------------------------------------
# Exercise 8 (Medium) - Extract links from HTML
# Using html.parser.HTMLParser (stdlib), return a list of (text, href) tuples
# for every <a> tag that HAS an href.
#   Expected for LINKS_HTML:
#   [('Home', '/'), ('Python docs', 'https://docs.python.org'), ('Contact', '/contact')]
# ---------------------------------------------------------------------------
LINKS_HTML = """<nav><a href="/">Home</a> | <a href="https://docs.python.org">Python docs</a>
<a name="no-href">Anchor only</a> <a href="/contact">Contact</a></nav>"""


def extract_links(html: str) -> list[tuple[str, str]]:
    pass


# ---------------------------------------------------------------------------
# Exercise 9 (Medium) - Save results to JSON and CSV
# Save `users` into folder/users.json (indent=2) and folder/users.csv with ONLY
# the columns id, name, email. Return the number of rows written to the CSV.
#   Expected: 2   and the CSV text starts with "id,name,email"
# ---------------------------------------------------------------------------
SAMPLE_USERS = [
    {"id": 1, "name": "Leanne Graham", "email": "Sincere@april.biz", "phone": "1-770"},
    {"id": 2, "name": "Ervin Howell", "email": "Shanna@melissa.tv", "phone": "010-692"},
]


def save_users(users: list[dict], folder: Path) -> int:
    pass


# ---------------------------------------------------------------------------
# Exercise 10 (Medium) - A retry decorator for flaky network calls
# Write a decorator factory `retry(times, delay)` that calls the function again
# when it raises ConnectionError, up to `times` attempts in total, sleeping
# `delay` seconds between attempts. If the last attempt fails, re-raise.
# Print "attempt N failed, retrying..." after each failure (except the last).
#   flaky() fails twice and then returns "data!"
#   Expected output:
#     attempt 1 failed, retrying...
#     attempt 2 failed, retrying...
#     'data!'
# ---------------------------------------------------------------------------
def retry(times: int = 3, delay: float = 0.1):
    pass


# ---------------------------------------------------------------------------
# Exercise 11 (Hard) - Scrape an HTML table
# Turn the table into a list of dicts using the header row as keys.
# Convert "population" to int (remove the commas).
# Then return a tuple: (rows, name_of_country_with_largest_population).
#   Expected:
#   ([{'country': 'Japan', 'capital': 'Tokyo', 'population': 124000000},
#     {'country': 'India', 'capital': 'New Delhi', 'population': 1428000000},
#     {'country': 'Italy', 'capital': 'Rome', 'population': 58900000}], 'India')
# Tip: HTMLParser with handle_starttag/handle_endtag/handle_data, collect
# cells per <tr>. (If you know bs4, you may try it too - but stdlib is enough.)
# ---------------------------------------------------------------------------
TABLE_HTML = """
<table id="countries">
  <tr><th>country</th><th>capital</th><th>population</th></tr>
  <tr><td>Japan</td><td>Tokyo</td><td>124,000,000</td></tr>
  <tr><td>India</td><td>New Delhi</td><td>1,428,000,000</td></tr>
  <tr><td>Italy</td><td>Rome</td><td>58,900,000</td></tr>
</table>
"""


def scrape_table(html: str) -> tuple[list[dict], str]:
    pass


# ---------------------------------------------------------------------------
# Exercise 12 (Hard, mini-challenge) - GitHub repo report
# a) summarize_repos(repos) is PURE (no network). Given a list of repo dicts
#    (keys: name, stargazers_count, language), return:
#    {"count": N, "total_stars": S, "top3": [names of 3 most-starred],
#     "languages": {language: count}}   (skip None languages)
#    Expected for SAMPLE_REPOS:
#    {'count': 5, 'total_stars': 1160, 'top3': ['big', 'mid', 'small'],
#     'languages': {'Python': 3, 'C': 1}}
# b) github_report(user) fetches https://api.github.com/users/<user>/repos?per_page=100
#    (with timeout + headers). If the network fails, print a message and use
#    SAMPLE_REPOS instead. Return summarize_repos(...) of the result.
# ---------------------------------------------------------------------------
SAMPLE_REPOS = [
    {"name": "small", "stargazers_count": 50, "language": "Python"},
    {"name": "big", "stargazers_count": 800, "language": "C"},
    {"name": "docs", "stargazers_count": 5, "language": None},
    {"name": "mid", "stargazers_count": 300, "language": "Python"},
    {"name": "tiny", "stargazers_count": 5, "language": "Python"},
]


def summarize_repos(repos: list[dict]) -> dict:
    pass


def github_report(user: str) -> dict:
    pass


# ---------------------------------------------------------------------------
# Test runner - do not change.
# ---------------------------------------------------------------------------
def show(label, func, *args):
    try:
        print(f"{label}: {func(*args)!r}")
    except Exception as e:
        print(f"{label}: ERROR -> {type(e).__name__}: {e}")


if __name__ == "__main__":
    show("Ex1a", build_url, "https://api.example.com", "/search", {"q": "red shoes", "page": 2})
    show("Ex1b", build_url, "https://api.example.com", "/users", {})
    show("Ex2 ", lambda: [status_family(c) for c in (200, 201, 301, 404, 429, 503, 99)])
    show("Ex3 ", describe_user, USER_JSON)
    show("Ex4a", lambda: get_api_key("PATH") is not None)
    show("Ex4b", get_api_key, "NO_SUCH_KEY_123")
    show("Ex5a", fetch_todo, 1)
    show("Ex5b", fetch_todo, 9999)
    show("Ex6 ", completion_rates, SAMPLE_TODOS)
    show("Ex7 ", lambda: list(paginate(fake_fetch_page) or []))
    show("Ex8 ", extract_links, LINKS_HTML)
    with tempfile.TemporaryDirectory() as tmp:   # files are deleted automatically afterwards
        show("Ex9 ", save_users, SAMPLE_USERS, Path(tmp))
        csv_file = Path(tmp) / "users.csv"
        if csv_file.exists():
            print("      CSV first line:", csv_file.read_text(encoding="utf-8").splitlines()[0])

    calls = {"n": 0}

    def flaky():
        calls["n"] += 1
        if calls["n"] < 3:
            raise ConnectionError("network hiccup")
        return "data!"

    decorator = retry(times=3, delay=0.05)
    show("Ex10", decorator(flaky) if decorator else lambda: None)
    show("Ex11", scrape_table, TABLE_HTML)
    show("Ex12a", summarize_repos, SAMPLE_REPOS)
    show("Ex12b", github_report, "python")
