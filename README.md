# Async Web Crawler

An asynchronous web crawler built using Python, asyncio, aiohttp, and BeautifulSoup.

## Features

- Fetches multiple webpages concurrently.
- Extracts webpage titles using BeautifulSoup.
- Uses asynchronous HTTP requests with aiohttp.
- Handles request errors and timeouts.
- Includes automated tests using pytest.

## Tech Stack

- Python
- asyncio
- aiohttp
- BeautifulSoup
- pytest
- pytest-asyncio

## Project Structure

```text
async-web-crawler/
├── crawler/
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── test_main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup and Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd async-web-crawler
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Crawler

```bash
python -m crawler.main
```

## Run Tests

```bash
python -m pytest -v
```

## What I Learned

- Building asynchronous functions in Python.
- Making concurrent HTTP requests using asyncio and aiohttp.
- Parsing HTML content using BeautifulSoup.
- Handling network errors and timeouts.
- Writing automated tests for asynchronous functions.
