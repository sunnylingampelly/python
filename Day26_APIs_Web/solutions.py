"""
Day 26 - Solutions: APIs and the web
Run:  python solutions.py
Try the exercises yourself first!
Exercises 5 and 12 use the internet; offline they return None / sample data.
"""

import csv
import functools
import json
import os
import tempfile
import time
import urllib.request
from collections import Counter
from collections.abc import Callable, Iterator
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode

BASE = "https://jsonplaceholder.typicode.com"
HEADERS = {"User-Agent": "day26-python-course/1.0"}


# Exercise 1 - urlencode escapes spaces and symbols for us.
def build_url(base: str, path: str, params: dict) -> str:
    url = base.rstrip("/") + "/" + path.lstrip("/")
    return f"{url}?{urlencode(params)}" if params else url


# Exercise 2 - integer division by 100 gives the "family" digit.
def status_family(code: int) -> str:
    families = {2: "success", 3: "redirect", 4: "client error", 5: "server error"}
    return families.get(code // 100, "unknown")


# Exercise 3 - json.loads gives nested dicts; index step by step.
USER_JSON = """{"id": 1, "name": "Leanne Graham", "email": "Sincere@april.biz",
 "address": {"street": "Kulas Light", "city": "Gwenborough", "geo": {"lat": "-37.3159"}}}"""


def describe_user(json_text: str) -> str:
    user = json.loads(json_text)
    return f"{user['name']} <{user['email']}> lives in {user['address']['city']}"


# Exercise 4 - os.environ.get returns None when missing; then give a helpful error.
def get_api_key(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"Missing {name}. In PowerShell run: $env:{name} = 'your-key'")
    return value


# Exercise 5 - HTTPError first (more specific), then URLError / TimeoutError.
def fetch_todo(todo_id: int) -> dict | None:
    request = urllib.request.Request(f"{BASE}/todos/{todo_id}", headers=HEADERS)
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as e:
        print(f"      (HTTP error {e.code})")
    except (URLError, TimeoutError):
        print("      (no internet connection)")
    return None


# Exercise 6 - count totals and completed per user, then compute percentages.
SAMPLE_TODOS = [
    {"userId": 1, "id": 1, "completed": True},
    {"userId": 1, "id": 2, "completed": False},
    {"userId": 3, "id": 3, "completed": True},
    {"userId": 2, "id": 4, "completed": False},
    {"userId": 1, "id": 5, "completed": True},
]


def completion_rates(todos: list[dict]) -> dict[int, float]:
    total = Counter(t["userId"] for t in todos)
    done = Counter(t["userId"] for t in todos if t["completed"])
    return {uid: round(done[uid] / total[uid] * 100, 1) for uid in sorted(total)}


# Exercise 7 - an endless page counter; stop at the first empty page.
FAKE_PAGES = {1: ["a", "b"], 2: ["c", "d"], 3: ["e"]}


def fake_fetch_page(page: int) -> list:
    return FAKE_PAGES.get(page, [])


def paginate(fetch_page: Callable[[int], list]) -> Iterator:
    page = 1
    while True:
        items = fetch_page(page)
        if not items:
            return
        yield from items
        page += 1


# Exercise 8 - remember the href at <a>, collect text until </a>.
LINKS_HTML = """<nav><a href="/">Home</a> | <a href="https://docs.python.org">Python docs</a>
<a name="no-href">Anchor only</a> <a href="/contact">Contact</a></nav>"""


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []
        self._href: str | None = None
        self._text: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self._href is not None:
            self.links.append(("".join(self._text).strip(), self._href))
            self._href = None


def extract_links(html: str) -> list[tuple[str, str]]:
    parser = LinkParser()
    parser.feed(html)
    return parser.links


# Exercise 9 - json.dump for JSON; DictWriter with extrasaction="ignore" for CSV.
SAMPLE_USERS = [
    {"id": 1, "name": "Leanne Graham", "email": "Sincere@april.biz", "phone": "1-770"},
    {"id": 2, "name": "Ervin Howell", "email": "Shanna@melissa.tv", "phone": "010-692"},
]


def save_users(users: list[dict], folder: Path) -> int:
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "users.json", "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2, ensure_ascii=False)
    with open(folder / "users.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "email"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(users)
    return len(users)


# Exercise 10 - a decorator FACTORY: retry(...) returns the real decorator.
def retry(times: int = 3, delay: float = 0.1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError:
                    if attempt == times:
                        raise               # give up: re-raise the last error
                    print(f"attempt {attempt} failed, retrying...")
                    time.sleep(delay)
        return wrapper
    return decorator


# Exercise 11 - collect cell texts per row, first row = headers.
TABLE_HTML = """
<table id="countries">
  <tr><th>country</th><th>capital</th><th>population</th></tr>
  <tr><td>Japan</td><td>Tokyo</td><td>124,000,000</td></tr>
  <tr><td>India</td><td>New Delhi</td><td>1,428,000,000</td></tr>
  <tr><td>Italy</td><td>Rome</td><td>58,900,000</td></tr>
</table>
"""


class TableParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.rows: list[list[str]] = []
        self._in_cell = False

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.rows.append([])
        elif tag in ("td", "th"):
            self._in_cell = True
            self.rows[-1].append("")

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self._in_cell = False

    def handle_data(self, data):
        if self._in_cell:
            self.rows[-1][-1] += data.strip()


def scrape_table(html: str) -> tuple[list[dict], str]:
    parser = TableParser()
    parser.feed(html)
    header, *body = parser.rows
    rows = [dict(zip(header, cells)) for cells in body]
    for row in rows:
        row["population"] = int(row["population"].replace(",", ""))
    biggest = max(rows, key=lambda r: r["population"])["country"]
    return rows, biggest


# Exercise 12 - pure function for the logic, separate function for the network.
SAMPLE_REPOS = [
    {"name": "small", "stargazers_count": 50, "language": "Python"},
    {"name": "big", "stargazers_count": 800, "language": "C"},
    {"name": "docs", "stargazers_count": 5, "language": None},
    {"name": "mid", "stargazers_count": 300, "language": "Python"},
    {"name": "tiny", "stargazers_count": 5, "language": "Python"},
]


def summarize_repos(repos: list[dict]) -> dict:
    by_stars = sorted(repos, key=lambda r: r["stargazers_count"], reverse=True)
    return {
        "count": len(repos),
        "total_stars": sum(r["stargazers_count"] for r in repos),
        "top3": [r["name"] for r in by_stars[:3]],
        "languages": dict(Counter(r["language"] for r in repos if r["language"]).most_common()),
    }


def github_report(user: str) -> dict:
    url = f"https://api.github.com/users/{user}/repos?" + urlencode({"per_page": 100})
    request = urllib.request.Request(url, headers={**HEADERS, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            repos = json.loads(response.read())
    except (HTTPError, URLError, TimeoutError) as e:
        print(f"      (could not fetch from GitHub: {type(e).__name__}; using sample data)")
        repos = SAMPLE_REPOS
    summary = summarize_repos(repos)
    summary["languages"] = dict(list(summary["languages"].items())[:5])  # keep output short
    return summary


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
    with tempfile.TemporaryDirectory() as tmp:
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
