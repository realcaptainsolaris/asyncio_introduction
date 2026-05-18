# file: retry_async.py
# run: uv run python retry_async.py
import asyncio
import httpx

URLS: list[str] = ["https://httpbin.org/status/500" for _ in range(10)]


async def fetch_with_retry(
    url: str, client: httpx.AsyncClient, retries: int = 3
) -> int:
    """
    Fetch with retry and backoff.
    Args:
        url: Target URL.
        client: HTTP client.
        retries: Number of attempts.
    Returns:
        HTTP status code or raises error.
    """
    for attempt in range(retries):
        try:
            response = await client.get(url, timeout=2.0)
            return response.status_code
        except (httpx.RequestError, httpx.TimeoutException):
            await asyncio.sleep(0.5 * (attempt + 1))
    raise RuntimeError(f"Failed: {url}")


async def main() -> list:
    """
    Execute with retry logic.
    Returns:
        Results or exceptions.
    """
    async with httpx.AsyncClient() as client:
        coroutines = [fetch_with_retry(url, client) for url in URLS]
        return await asyncio.gather(*coroutines, return_exceptions=True)


if __name__ == "__main__":
    results = asyncio.run(main())
    for result in results:
        if isinstance(result, Exception):
            print("Error:", result)
        else:
            print("OK:", result)
