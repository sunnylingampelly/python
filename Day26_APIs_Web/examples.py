"""
Day 26 - APIs and the web
Run:  python examples.py

- Everything that MUST run uses only the standard library (urllib, json, csv, html.parser).
- Network calls are wrapped in try/except: if you are offline you get a friendly
  message and the script still finishes normally.
- Code for the third-party libraries `requests` and `beautifulsoup4` runs only
  if they are installed (pip install requests beautifulsoup4).
- Results are saved into an `output/` folder next to this file.
"""

import csv
import json
import os
import time
import urllib.request
from collections.abc import Iterator
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse, parse_qs
from urllib.robotparser import RobotFileParser

BASE = "https://jsonplaceholder.typicode.com"
GITHUB = "https://api.github.com"
HEADERS = {"User-Agent": "day26-python-course/1.0", "Accept": "application/json"}
TIMEOUT = 10  # seconds - ALWAYS use a timeout
OUTPUT_DIR = Path(__file__).parent / "output"

ONLINE = True  # becomes False after the first network failure, so we don't wait again and again


def get_json(url: str, params: dict | None = None) -> dict | list | None:
    """GET a URL and return the decoded JSON, or None if anything goes wrong."""
    global ONLINE
    if not ONLINE:
        return None
    if params:
        url = f"{url}?{urlencode(params)}"
    request = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            body = response.read().decode("utf-8")
            return json.loads(body)
    except HTTPError as e:                      # server answered, but with 4xx / 5xx
        print(f"  [HTTP error {e.code}] {url}")
    except (URLError, TimeoutError) as e:       # no internet, DNS problem, too slow
        print(f"  [Offline?] Could not reach {urlparse(url).netloc}: {getattr(e, 'reason', e)}")
        print("  (Connect to the internet to see the live results. Continuing...)")
        ONLINE = False
    return None


print("\n=== 1. Anatomy of a URL ===")
url = "https://api.example.com:443/v1/users?page=2&limit=10#top"
parts = urlparse(url)
print("scheme  :", parts.scheme)
print("host    :", parts.hostname)
print("port    :", parts.port)
print("path    :", parts.path)
print("query   :", parts.query, "->", parse_qs(parts.query))
print("fragment:", parts.fragment)
print("urlencode handles spaces and symbols:", urlencode({"q": "python & regex", "page": 1}))


print("\n=== 2. A GET request with urllib (status, headers, body) ===")
try:
    req = urllib.request.Request(f"{BASE}/todos/1", headers=HEADERS)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        print("status      :", resp.status, resp.reason)
        print("content-type:", resp.headers["Content-Type"])
        raw = resp.read()
        print("raw bytes   :", raw[:40], "...")
        todo = json.loads(raw.decode("utf-8"))
        print("as Python   :", todo)
        print("title       :", todo["title"], "| completed:", todo["completed"])
except (URLError, TimeoutError) as e:
    print("Could not connect (are you offline?):", getattr(e, "reason", e))
    ONLINE = False


print("\n=== 3. GET with query parameters ===")
todos = get_json(f"{BASE}/todos", params={"userId": 1, "completed": "true"})
if todos is not None:
    print(f"User 1 has {len(todos)} completed todos. First 3:")
    for t in todos[:3]:
        print("  -", t["title"])


print("\n=== 4. Nested resources (REST style) ===")
post = get_json(f"{BASE}/posts/1")
comments = get_json(f"{BASE}/posts/1/comments")
if post and comments:
    print("Post title:", post["title"][:50])
    print("Number of comments:", len(comments))
    print("Commenter emails:", [c["email"] for c in comments][:3])


print("\n=== 5. POST JSON with urllib ===")
if ONLINE:
    payload = {"title": "Learning APIs", "body": "Day 26 is fun", "userId": 1}
    req = urllib.request.Request(
        f"{BASE}/posts",
        data=json.dumps(payload).encode("utf-8"),   # body must be BYTES
        headers={**HEADERS, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            print("status:", resp.status, "(201 = Created)")
            print("server answered:", json.loads(resp.read()))
            print("(JSONPlaceholder is a fake API: the post is not really saved)")
    except (URLError, TimeoutError) as e:
        print("POST failed:", getattr(e, "reason", e))
else:
    print("Skipped (offline).")


print("\n=== 6. PUT, PATCH, DELETE ===")
if ONLINE:
    for method, body in [("PUT", {"id": 1, "title": "new", "body": "all new", "userId": 1}),
                         ("PATCH", {"title": "only the title changes"}),
                         ("DELETE", None)]:
        req = urllib.request.Request(
            f"{BASE}/posts/1",
            data=json.dumps(body).encode() if body else None,
            headers={**HEADERS, "Content-Type": "application/json"},
            method=method,
        )
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                print(f"{method:6} -> {resp.status} {json.loads(resp.read() or b'{}')}")
        except (URLError, TimeoutError) as e:
            print(f"{method} failed:", getattr(e, "reason", e))
else:
    print("Skipped (offline).")


print("\n=== 7. Status codes and error handling ===")
STATUS_MEANING = {200: "OK", 201: "Created", 204: "No Content", 301: "Moved", 400: "Bad Request",
                  401: "Unauthorized", 403: "Forbidden", 404: "Not Found",
                  429: "Too Many Requests", 500: "Server Error", 503: "Unavailable"}
for code, meaning in STATUS_MEANING.items():
    family = {2: "success", 3: "redirect", 4: "client error (you)", 5: "server error (them)"}[code // 100]
    print(f"  {code} {meaning:18} -> {family}")

if ONLINE:
    try:
        urllib.request.urlopen(
            urllib.request.Request(f"{GITHUB}/users/this-user-should-not-exist-xyz-123", headers=HEADERS),
            timeout=TIMEOUT,
        )
    except HTTPError as e:            # catch the more specific error FIRST
        print("Expected error -> HTTPError with code", e.code)
    except URLError as e:
        print("Network problem:", e.reason)

# A timeout example: an address that never answers (port 81 is usually closed/filtered).
try:
    urllib.request.urlopen("http://10.255.255.1:81", timeout=0.5)
except (URLError, TimeoutError, OSError) as e:
    print("Timeout demo ->", type(e).__name__, "(the program did NOT hang, thanks to timeout=)")


print("\n=== 8. A real API: GitHub ===")
user = get_json(f"{GITHUB}/users/python")
if user:
    print(f"{user['login']} | name: {user.get('name')} | public repos: {user['public_repos']}")
repos = get_json(f"{GITHUB}/users/python/repos", params={"sort": "updated", "per_page": 5})
if repos:
    print("5 recently updated repos:")
    for r in repos:
        print(f"  {r['name']:25} stars: {r['stargazers_count']}")


print("\n=== 9. API keys and environment variables ===")
key = os.environ.get("DAY26_API_KEY")
print("DAY26_API_KEY is set?", key is not None)
# For the demo we set one INSIDE this process only (normally you set it in the terminal):
#   PowerShell:  $env:DAY26_API_KEY = "secret-123"
os.environ["DAY26_API_KEY"] = "secret-123"
key = os.environ["DAY26_API_KEY"]
auth_header = {"Authorization": f"Bearer {key}"}
print("Header we would send:", {"Authorization": "Bearer " + key[:3] + "***"})  # never print full keys!
try:
    os.environ["SOME_MISSING_KEY"]
except KeyError:
    print("os.environ['SOME_MISSING_KEY'] -> KeyError (use .get() for optional values)")


print("\n=== 10. Pagination with a generator ===")


def paginate(url: str, per_page: int = 25, max_pages: int = 10) -> Iterator[dict]:
    """Yield items one by one, fetching a new page only when needed."""
    for page in range(1, max_pages + 1):
        batch = get_json(url, params={"_page": page, "_limit": per_page})
        if not batch:          # empty list (or None when offline) -> stop
            return
        print(f"  ...fetched page {page} ({len(batch)} items)")
        yield from batch
        time.sleep(0.1)        # be polite to the server


all_posts = list(paginate(f"{BASE}/posts", per_page=25))
print("Total posts collected:", len(all_posts))


print("\n=== 11. Saving results to JSON and CSV ===")
if all_posts:
    OUTPUT_DIR.mkdir(exist_ok=True)
    json_path = OUTPUT_DIR / "posts.json"
    json_path.write_text(json.dumps(all_posts[:10], indent=2, ensure_ascii=False), encoding="utf-8")
    csv_path = OUTPUT_DIR / "posts.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "userId", "title"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(all_posts)
    print("Saved:", json_path.name, "and", csv_path.name, "in", OUTPUT_DIR)
else:
    print("Nothing to save (offline).")


print("\n=== 12. The requests library (third-party) ===")
try:
    import requests
except ImportError:
    requests = None
    print("requests is not installed. Install with: pip install requests")
    print("Then this section shows: requests.get(url, params=..., timeout=10).json()")

if requests is not None and ONLINE:
    try:
        r = requests.get(f"{BASE}/comments", params={"postId": 1}, headers=HEADERS, timeout=TIMEOUT)
        r.raise_for_status()
        print("GET  ->", r.status_code, "| ok:", r.ok, "| url built for us:", r.url)
        print("       first comment by:", r.json()[0]["email"])

        r = requests.post(f"{BASE}/posts", json={"title": "Hi", "body": "Hello", "userId": 1},
                          timeout=TIMEOUT)
        print("POST ->", r.status_code, r.json())

        r = requests.get(f"{GITHUB}/users/this-user-should-not-exist-xyz-123", timeout=TIMEOUT)
        r.raise_for_status()
    except requests.exceptions.HTTPError as e:
        print("HTTPError from raise_for_status():", e.response.status_code)
    except requests.exceptions.RequestException as e:
        print("Network problem with requests:", type(e).__name__)

    try:
        with requests.Session() as s:                # reuse one connection for many calls
            s.headers.update(HEADERS)
            names = [s.get(f"{BASE}/users/{n}", timeout=TIMEOUT).json()["name"] for n in (1, 2, 3)]
            print("Session results:", names)
    except requests.exceptions.RequestException as e:
        print("Session failed:", type(e).__name__)


print("\n=== 13. robots.txt (polite scraping) ===")
ROBOTS_TXT = """
User-agent: *
Disallow: /admin/
Disallow: /private/
Crawl-delay: 2
"""
rp = RobotFileParser()
rp.parse(ROBOTS_TXT.splitlines())  # normally: rp.set_url(".../robots.txt"); rp.read()
for path in ["/products/", "/admin/users", "/private/data", "/about"]:
    print(f"  may we fetch {path:15}? {rp.can_fetch('my-bot', 'https://shop.example.com' + path)}")
print("  crawl delay:", rp.crawl_delay("my-bot"), "seconds")


print("\n=== 14. Scraping HTML (hardcoded page, no network needed) ===")
SHOP_HTML = """
<html>
  <head><title>Demo Shop</title></head>
  <body>
    <h1 id="main">Today's products</h1>
    <div class="product">
      <h2 class="name">Coffee Mug</h2><span class="price">$12.50</span>
      <a href="/products/mug">Details</a>
    </div>
    <div class="product">
      <h2 class="name">Python Book</h2><span class="price">$39.99</span>
      <a href="/products/book">Details</a>
    </div>
    <div class="product sale">
      <h2 class="name">Sticker Pack</h2><span class="price">$3.00</span>
      <a href="/products/stickers">Details</a>
    </div>
  </body>
</html>
"""

# 14a. Standard library: html.parser.HTMLParser (always available)


class ProductParser(HTMLParser):
    """Collect product names, prices and links by reacting to start/end tags and text."""

    def __init__(self) -> None:
        super().__init__()
        self.products: list[dict] = []
        self._field: str | None = None  # which field the next text belongs to

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get("class") or "").split()
        if tag == "div" and "product" in classes:
            self.products.append({})
        elif tag == "h2" and "name" in classes:
            self._field = "name"
        elif tag == "span" and "price" in classes:
            self._field = "price"
        elif tag == "a" and self.products:
            self.products[-1]["url"] = attrs.get("href")

    def handle_data(self, data):
        if self._field and data.strip():
            value = data.strip()
            self.products[-1][self._field] = float(value.strip("$")) if self._field == "price" else value
            self._field = None


parser = ProductParser()
parser.feed(SHOP_HTML)
print("With html.parser (stdlib):")
for p in parser.products:
    print(f"  {p['name']:13} {p['price']:>6.2f}  {p['url']}")

# 14b. BeautifulSoup (much easier) - only if installed
try:
    from bs4 import BeautifulSoup
except ImportError:
    BeautifulSoup = None
    print("beautifulsoup4 is not installed. Install with: pip install beautifulsoup4")

if BeautifulSoup is not None:
    soup = BeautifulSoup(SHOP_HTML, "html.parser")
    print("With BeautifulSoup:")
    print("  title          :", soup.title.text)
    print("  h1 by id       :", soup.select_one("#main").get_text(strip=True))
    print("  first price    :", soup.find("span", class_="price").text)
    print("  all links      :", [a["href"] for a in soup.find_all("a")])
    print("  on sale        :", soup.select_one("div.sale h2").text)
    products = [
        {
            "name": card.select_one(".name").get_text(strip=True),
            "price": float(card.select_one(".price").text.strip("$")),
            "url": card.a["href"],
        }
        for card in soup.select("div.product")
    ]
    print("  products       :", products)
    print("  total of prices:", round(sum(p["price"] for p in products), 2))

print("\nDone! All Day 26 examples ran.")
