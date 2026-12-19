
import asyncio
import aiohttp
from bs4 import BeautifulSoup
import time


URLS = [
    "https://example.com",
    "https://www.python.org",
    "https://github.com"
]


async def fetch(session, url):
    """Fetch a webpage and extract its title."""

    try:
        async with session.get(url) as response:
            html = await response.text()

            soup = BeautifulSoup(html, "html.parser")

            title = soup.title.string if soup.title else "No title"

            return {
                "url": url,
                "status": response.status,
                "title": title.strip()
            }

    except (aiohttp.ClientError, asyncio.TimeoutError) as error:
        return {
            "url": url,
            "error": str(error)
        }


async def main():
    start = time.perf_counter()
    
    timeout = aiohttp.ClientTimeout(total=15)

    async with aiohttp.ClientSession(timeout=timeout) as session:

        results = await asyncio.gather(
            *(fetch(session, url) for url in URLS)
        )

    for result in results:
        print(result)

    elapsed = time.perf_counter() - start
    print(f"\nExecution time: {elapsed:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())
