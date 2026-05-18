# file: bounded_async.py
# run: uv run python bounded_async.py
import asyncio
import httpx
import time

URLS: list[str] = ["https://httpbin.org/delay/1" for _ in range(50)]
SEM: asyncio.Semaphore = asyncio.Semaphore(10)


async def fetch(url: str, client: httpx.AsyncClient) -> int:
    """
    Fetch a URL with concurrency control.
    Args:
        url: Target URL.
        client: Shared HTTP client.
    Returns:
        HTTP status code.
    """
    async with SEM:
        response = await client.get(url)
        return response.status_code


async def main() -> list[int]:
    """
    Execute requests with bounded concurrency.
    Returns:
        List of status codes.
    """
    async with httpx.AsyncClient() as client:
        coroutines: list = [fetch(url, client) for url in URLS]
        return await asyncio.gather(*coroutines)


if __name__ == "__main__":
    start: float = time.perf_counter()
    results = asyncio.run(main())
    end: float = time.perf_counter()
    for url, status in zip(URLS, results):
        print(url, status)
    print(f"Bounded async time: {end - start:.2f}s")
