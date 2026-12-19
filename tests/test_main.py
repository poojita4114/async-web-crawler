import pytest
from crawler.main import fetch
import aiohttp


class MockResponse:

    def __init__(self, html, status=200):
        self.html = html
        self.status = status

    async def text(self):
        return self.html

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        pass


class MockSession:

    def __init__(self, response):
        self.response = response

    def get(self, url):
        return self.response
    
class ErrorResponse:

    async def __aenter__(self):
        raise aiohttp.ClientError("Connection failed")

    async def __aexit__(self, *args):
        pass


@pytest.mark.asyncio
async def test_fetch_extracts_title():

    html = "<html><head><title>Test Page</title></head></html>"

    session = MockSession(MockResponse(html))

    result = await fetch(session, "https://test.com")

    assert result["title"] == "Test Page"
    assert result["status"] == 200


@pytest.mark.asyncio
async def test_fetch_handles_missing_title():

    html = "<html><body><h1>Hello</h1></body></html>"

    session = MockSession(MockResponse(html))

    result = await fetch(session, "https://test.com")

    assert result["title"] == "No title"


@pytest.mark.asyncio
async def test_fetch_handles_request_error():

    session = MockSession(
        ErrorResponse()
    )

    result = await fetch(session, "https://test.com")

    assert "error" in result
