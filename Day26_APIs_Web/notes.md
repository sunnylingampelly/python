# Day 26 — APIs and the Web

**Date:** Saturday 26 Dec 2026 · **Time:** ~3 hours

## 🎯 Today's goals
- Understand how the web works: client, server, **HTTP request and response**
- Know the HTTP **methods** (GET, POST, PUT, PATCH, DELETE), **status codes** and **headers**
- Understand what a **REST API** is and why it sends **JSON**
- Call APIs with the standard library (`urllib.request`) **and** with the popular `requests` library
- Send query parameters, POST data, handle errors and **timeouts**
- Keep **API keys** secret with environment variables
- Handle **pagination**
- Scrape a web page with **BeautifulSoup** — and do it ethically (`robots.txt`)
- Save results to JSON and CSV

---

## 1. How the web works

When you open `https://api.github.com/users/python` in a browser, this happens:

```
 Your program (CLIENT)                          SERVER (api.github.com)
 ─────────────────────                          ───────────────────────
        │   1. REQUEST                                   │
        │   GET /users/python                            │
        │   Host: api.github.com                         │
        │   Accept: application/json                     │
        │ ─────────────────────────────────────────────▶ │
        │                                                │  2. server finds the data
        │   3. RESPONSE                                  │
        │   200 OK                                       │
        │   Content-Type: application/json               │
        │   {"login": "python", "public_repos": 80, ...} │
        │ ◀───────────────────────────────────────────── │
```

> **Analogy — a restaurant:** you (the client) give an **order** (request) to the waiter. The kitchen (server)
> prepares it and the waiter brings back a **plate** (response) with a note: "OK" or "Sorry, we don't have that" (status code).

**HTTP** = HyperText Transfer Protocol: the rules for this conversation. **HTTPS** = the same, but encrypted.

### Parts of a URL

```
https://api.example.com:443/v1/users?page=2&limit=10#top
└─┬─┘   └──────┬──────┘ └┬┘└───┬───┘└──────┬───────┘└┬┘
scheme       host       port  path     query string  fragment
```

The **query string** (`?page=2&limit=10`) sends extra **parameters** as `key=value` pairs joined with `&`.

### A request has

1. a **method** (what you want to do)
2. a **URL** (what resource)
3. **headers** (extra info: who you are, what format you want, your API key…)
4. an optional **body** (data you send, for POST/PUT/PATCH)

### A response has

1. a **status code** (did it work?)
2. **headers** (content type, size, rate limits…)
3. a **body** (the data — HTML for web pages, JSON for APIs)

---

## 2. HTTP methods

| Method | Meaning | CRUD | Example |
|---|---|---|---|
| `GET` | read data | Read | get a list of posts |
| `POST` | create new data | Create | create a new post |
| `PUT` | replace data completely | Update | replace post 1 |
| `PATCH` | change part of the data | Update | change only the title of post 1 |
| `DELETE` | delete data | Delete | delete post 1 |

GET should **never change** anything on the server. It is "safe".

## 3. Status codes

| Range | Meaning | Common codes |
|---|---|---|
| **1xx** | info | rarely seen |
| **2xx** | ✅ success | `200 OK`, `201 Created`, `204 No Content` |
| **3xx** | redirect | `301 Moved Permanently`, `304 Not Modified` |
| **4xx** | ❌ **your** mistake (client error) | `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `429 Too Many Requests` |
| **5xx** | 💥 **server's** mistake | `500 Internal Server Error`, `502 Bad Gateway`, `503 Service Unavailable` |

> Easy memory: **4xx = you**, **5xx = them**.

## 4. Headers

Headers are `Name: value` pairs. Common ones:

| Header | Direction | Meaning |
|---|---|---|
| `User-Agent` | request | who is calling ("my-script/1.0") |
| `Accept` | request | format I want (`application/json`) |
| `Content-Type` | both | format of the body (`application/json`, `text/html`) |
| `Authorization` | request | credentials, e.g. `Bearer <token>` |
| `X-RateLimit-Remaining` | response | how many calls you have left |

## 5. JSON and REST APIs

An **API** (Application Programming Interface) is a door into another program. A **web API** is that door over HTTP.

A **REST API** organises data as **resources** with clear URLs, and uses the HTTP methods on them:

```
GET    /posts        -> list all posts
GET    /posts/1      -> one post
POST   /posts        -> create a post
PATCH  /posts/1      -> change post 1
DELETE /posts/1      -> delete post 1
GET    /posts/1/comments -> comments of post 1
```

APIs usually answer in **JSON** — which maps perfectly to Python (you learned `json` on Day 16):

| JSON | Python |
|---|---|
| object `{}` | `dict` |
| array `[]` | `list` |
| string | `str` |
| number | `int` / `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

Free practice APIs (no key needed):
- **https://jsonplaceholder.typicode.com** — fake posts, users, todos (POST works but is not really saved)
- **https://api.github.com** — real public GitHub data (limit: 60 requests/hour without a key)

---

## 6. `urllib.request` — the standard library way

No installation needed. A bit more code than `requests`, but always available.

```python
import json
import urllib.request

url = "https://jsonplaceholder.typicode.com/todos/1"
with urllib.request.urlopen(url, timeout=10) as response:
    print(response.status)                        # 200
    print(response.headers["Content-Type"])       # application/json; charset=utf-8
    data = json.loads(response.read().decode("utf-8"))

print(data)
# {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}
```

**Query parameters** — build them safely with `urllib.parse.urlencode` (it escapes spaces and special characters):

```python
from urllib.parse import urlencode

params = {"userId": 1, "completed": "true"}
url = "https://jsonplaceholder.typicode.com/todos?" + urlencode(params)
# https://jsonplaceholder.typicode.com/todos?userId=1&completed=true
```

**Headers and POST** — use a `Request` object:

```python
payload = json.dumps({"title": "Learn APIs", "body": "Day 26", "userId": 1}).encode("utf-8")
req = urllib.request.Request(
    "https://jsonplaceholder.typicode.com/posts",
    data=payload,                                   # having data makes it a POST
    headers={"Content-Type": "application/json", "User-Agent": "day26-course/1.0"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=10) as resp:
    print(resp.status)                    # 201
    print(json.loads(resp.read()))        # {'title': 'Learn APIs', 'body': 'Day 26', 'userId': 1, 'id': 101}
```

**Errors in urllib:**

```python
from urllib.error import HTTPError, URLError

try:
    urllib.request.urlopen("https://api.github.com/users/this-user-does-not-exist-xyz", timeout=10)
except HTTPError as e:          # server answered with 4xx/5xx
    print("HTTP error:", e.code)          # HTTP error: 404
except URLError as e:           # no internet, DNS error, refused connection...
    print("Network problem:", e.reason)
except TimeoutError:
    print("Too slow!")
```

⚠️ `HTTPError` is a subclass of `URLError`, so catch `HTTPError` **first**.

---

## 7. The `requests` library — the friendly way

`requests` is the most popular third-party Python package. It is **not** in the standard library, so install it
(inside your virtual environment — remember Day 15):

```
pip install requests
```

```python
import requests

r = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)
r.status_code        # 200
r.ok                 # True  (status < 400)
r.headers["Content-Type"]   # 'application/json; charset=utf-8'
r.json()             # {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}
r.text               # the body as a string
```

**Parameters, headers, POST:**

```python
r = requests.get(
    "https://jsonplaceholder.typicode.com/comments",
    params={"postId": 1},                       # requests builds ?postId=1 for you
    headers={"User-Agent": "day26-course/1.0"},
    timeout=10,
)
len(r.json())    # 5

r = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={"title": "Hi", "body": "Hello", "userId": 1},   # json= encodes and sets Content-Type
    timeout=10,
)
r.status_code    # 201
```

**Error handling with requests:**

```python
try:
    r = requests.get("https://api.github.com/users/python", timeout=5)
    r.raise_for_status()                 # raises HTTPError for 4xx/5xx
    user = r.json()
except requests.exceptions.Timeout:
    print("The server is too slow")
except requests.exceptions.ConnectionError:
    print("No internet connection?")
except requests.exceptions.HTTPError as e:
    print("Bad status:", e.response.status_code)
except requests.exceptions.RequestException as e:   # parent of all the above
    print("Something else went wrong:", e)
```

**Session** — reuse the connection and headers for many calls (faster):

```python
with requests.Session() as s:
    s.headers.update({"User-Agent": "day26-course/1.0"})
    for n in range(1, 4):
        print(s.get(f"https://jsonplaceholder.typicode.com/users/{n}", timeout=10).json()["name"])
```

| Task | `urllib` | `requests` |
|---|---|---|
| install | built in | `pip install requests` |
| GET JSON | `json.loads(urlopen(url).read())` | `requests.get(url).json()` |
| params | `urlencode(params)` | `params=params` |
| POST JSON | `Request(url, data=json.dumps(d).encode(), method="POST")` | `requests.post(url, json=d)` |
| status error | raises `HTTPError` automatically | call `r.raise_for_status()` |

### Timeouts — ALWAYS

Without a timeout, your program can wait **forever** if a server does not answer. Always pass `timeout=`.

---

## 8. API keys and environment variables

Many APIs need a **key** (like a password) so they know who you are.

❌ **Never** write the key in your code. If you push it to GitHub, bots will find it within minutes.

✅ Put it in an **environment variable** and read it with `os.environ`:

```python
import os

api_key = os.environ.get("WEATHER_API_KEY")      # None if not set
if api_key is None:
    print("Please set WEATHER_API_KEY first")
headers = {"Authorization": f"Bearer {api_key}"}
```

Setting an environment variable:

```powershell
# PowerShell (only for the current terminal window)
$env:WEATHER_API_KEY = "abc123"
python app.py
```

```bash
# macOS / Linux
export WEATHER_API_KEY="abc123"
```

Many projects use a `.env` file + the `python-dotenv` package (`pip install python-dotenv`), and **add `.env` to `.gitignore`**.

- `os.environ["KEY"]` → raises `KeyError` if missing (good when the key is required)
- `os.environ.get("KEY", "default")` → returns a default if missing

---

## 9. Pagination

APIs don't send 10,000 items at once. They send **pages**. You ask for page 1, then page 2... until a page is empty.

```python
def fetch_all(url: str, per_page: int = 20) -> list[dict]:
    items, page = [], 1
    while True:
        batch = get_json(f"{url}?_page={page}&_limit={per_page}")
        if not batch:              # empty page -> no more data
            break
        items.extend(batch)
        page += 1
    return items
```

Common pagination styles:
- **page number**: `?page=2&per_page=50` (GitHub, JSONPlaceholder uses `_page` / `_limit`)
- **offset/limit**: `?offset=100&limit=50`
- **cursor / next link**: the response contains `"next": "https://..."` or a `Link` header. Follow it until it is missing.

A **generator** (Day 23) is a beautiful way to do pagination — it yields items one by one and fetches the next page only when needed.

Be polite: add a small `time.sleep()` between many requests and respect **rate limits** (status `429`).

---

## 10. Web scraping basics

**Scraping** = downloading a normal web page (HTML) and pulling data out of it — when there is **no API**.

### Ethics and rules ⚖️

1. **Prefer an API** if one exists.
2. Read the site's **Terms of Service**.
3. Check **`robots.txt`** (e.g. `https://example.com/robots.txt`) — it says which pages bots may visit.
4. Go **slowly** (sleep between requests), set a clear `User-Agent`.
5. Don't scrape personal data, and don't republish copyrighted content.

Python can read `robots.txt` for you:

```python
from urllib.robotparser import RobotFileParser
rp = RobotFileParser("https://www.python.org/robots.txt")
rp.read()
rp.can_fetch("my-bot", "https://www.python.org/about/")    # True or False
```

### HTML in 30 seconds

```html
<div class="product">
  <h2 class="name">Coffee Mug</h2>
  <span class="price">$12.50</span>
  <a href="/mug">Details</a>
</div>
```
- `<div>`, `<h2>`, `<a>` are **tags**; `class="name"` and `href="/mug"` are **attributes**.
- Tags are nested like a tree.

### BeautifulSoup

```
pip install beautifulsoup4
```
(The package name is `beautifulsoup4` but you import `bs4`.)

```python
from bs4 import BeautifulSoup

soup = BeautifulSoup(html_text, "html.parser")      # html.parser is built into Python

soup.title.text                         # text of <title>
soup.find("h2")                         # first <h2>
soup.find_all("a")                      # list of all <a> tags
soup.find("span", class_="price").text  # class_ with underscore (class is a Python keyword)
link["href"]                            # read an attribute
soup.select("div.product h2.name")      # CSS selectors
soup.select_one("#main")                # first match of a CSS selector
tag.get_text(strip=True)                # text without extra spaces
```

Typical scraping loop:

```python
products = []
for card in soup.select("div.product"):
    products.append({
        "name": card.select_one(".name").get_text(strip=True),
        "price": float(card.select_one(".price").text.strip("$")),
        "url": card.a["href"],
    })
```

Without bs4 you can use the standard library `html.parser.HTMLParser` — more work, but no install (see `examples.py`).

⚠️ Pages built by JavaScript (React apps…) may have empty HTML. For those, look for the API the page calls
(browser DevTools → Network tab) or use a browser tool like Selenium/Playwright.

---

## 11. Saving results

```python
import csv, json
from pathlib import Path

out = Path(__file__).parent

# JSON - keeps nested structure
(out / "posts.json").write_text(json.dumps(posts, indent=2, ensure_ascii=False), encoding="utf-8")

# CSV - flat table, opens in Excel
with open(out / "posts.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "title"], extrasaction="ignore")
    writer.writeheader()
    writer.writerows(posts)
```

`extrasaction="ignore"` lets you write only the columns you choose from bigger dicts.

---

## ⚠️ Common mistakes

**1. No timeout**
```python
# ❌ can hang forever
requests.get(url)
# ✅
requests.get(url, timeout=10)
```

**2. Not checking the status**
```python
# ❌ r.json() on a 404 page may crash or give an error dict
data = requests.get(url, timeout=10).json()
# ✅
r = requests.get(url, timeout=10)
r.raise_for_status()
data = r.json()
```

**3. Building query strings by hand**
```python
# ❌ spaces and & in the value break the URL
url = f"https://api.example.com/search?q={text}"
# ✅
requests.get("https://api.example.com/search", params={"q": text}, timeout=10)
url = "https://api.example.com/search?" + urlencode({"q": text})
```

**4. Hard-coded secrets**
```python
# ❌
API_KEY = "sk-live-1234567890"
# ✅
API_KEY = os.environ["MY_API_KEY"]
```

**5. Forgetting to decode bytes (urllib)**
```python
# ❌ response.read() gives bytes: b'{"id": 1}'
# ✅ json.loads(response.read().decode("utf-8"))   (json.loads also accepts bytes)
```

**6. `data=` vs `json=` in requests**
```python
# ❌ data=dict sends form data, not JSON
requests.post(url, data={"a": 1})
# ✅ json= sends JSON with the right Content-Type
requests.post(url, json={"a": 1}, timeout=10)
```

**7. Catching `URLError` before `HTTPError`**
```python
# ❌ the HTTPError branch is never reached
except URLError: ...
except HTTPError: ...
# ✅ the more specific one first
except HTTPError: ...
except URLError: ...
```

**8. `class=` in BeautifulSoup** → use `class_=` (with underscore).

---

## 📋 Cheat sheet

```python
# --- urllib (stdlib) ---
import json, urllib.request
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError
url = base + "?" + urlencode({"k": "v"})
req = urllib.request.Request(url, data=json.dumps(d).encode(), method="POST",
                             headers={"Content-Type": "application/json", "User-Agent": "me/1.0"})
with urllib.request.urlopen(req, timeout=10) as r:
    r.status; r.headers["Content-Type"]; data = json.loads(r.read())

# --- requests (pip install requests) ---
import requests
r = requests.get(url, params={...}, headers={...}, timeout=10)
r = requests.post(url, json={...}, timeout=10)   # also put / patch / delete
r.status_code  r.ok  r.raise_for_status()  r.json()  r.text  r.headers
except requests.exceptions.RequestException

# --- secrets ---
import os; key = os.environ.get("API_KEY")        # $env:API_KEY="..." in PowerShell

# --- scraping (pip install beautifulsoup4) ---
from bs4 import BeautifulSoup
soup = BeautifulSoup(html, "html.parser")
soup.find("tag", class_="x")  soup.find_all("a")  soup.select("div.card a")
tag.get_text(strip=True)  tag["href"]  tag.get("href")

# Status: 2xx ok, 3xx redirect, 4xx you, 5xx server
# Methods: GET read, POST create, PUT/PATCH update, DELETE delete
```

---

## 💼 Interview questions

**Q1. What is the difference between GET and POST?**
GET reads data; parameters go in the URL; it should not change anything on the server.
POST sends data in the request body to create something; it is not safe to repeat blindly.

**Q2. What does a 401 vs 403 vs 404 mean?**
401: you are not authenticated (no/invalid credentials). 403: you are authenticated but not allowed.
404: the resource does not exist.

**Q3. What is a REST API?**
An API style where data is organised as resources with URLs (`/users/5`), and HTTP methods
(GET/POST/PUT/PATCH/DELETE) say what to do with them. It is stateless and usually uses JSON.

**Q4. Why should you always set a timeout?**
Without it, a request to a slow or dead server can block your program forever.

**Q5. How do you keep API keys safe?**
Never hard-code them; read them from environment variables or a `.env` file that is in `.gitignore`;
use a secrets manager in production.

**Q6. What is pagination and how do you handle it?**
The API splits large results into pages. You loop: request a page, process it, request the next page
(page number, offset, or a "next" link) until there is no more data. A generator fits this well.

**Q7. PUT vs PATCH?**
PUT replaces the whole resource with what you send; PATCH changes only the fields you send.

**Q8. Is web scraping legal/ethical? What do you check first?**
It depends. Check for an official API, the Terms of Service and `robots.txt`; scrape slowly,
identify yourself, avoid personal data and copyrighted content.

---

## ✅ Checklist before moving on

- [ ] I can explain request/response, methods, status codes and headers
- [ ] I can read a URL and name its parts (scheme, host, path, query)
- [ ] I can GET JSON with `urllib.request` and with `requests`
- [ ] I can send query parameters safely (`urlencode` / `params=`)
- [ ] I can POST JSON
- [ ] I always use `timeout=` and handle errors (`HTTPError`, `URLError`, `RequestException`)
- [ ] I read API keys from environment variables, never from code
- [ ] I can loop through paginated results
- [ ] I can extract data from HTML with BeautifulSoup (`find`, `find_all`, `select`)
- [ ] I know what `robots.txt` is and the rules of polite scraping
- [ ] I can save results to JSON and CSV
