# file: naive_async.py
# run: uv run python naive_async.py
import asyncio
import httpx
import time

URLS: list[str] = ["https://httpbin.org/delay/1" for _ in range(50)]


async def fetch(url: str, client: httpx.AsyncClient) -> int:
    """
    Perform a single HTTP request.
    Args:
        url: Target URL.
        client: Shared HTTP client.
    Returns:
        HTTP status code.
    """
    response = await client.get(url)
    return response.status_code


async def main() -> list[int]:
    """
    Execute all requests concurrently without limits.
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
    print(f"Naive async time: {end - start:.2f}s")
    print(len(results), "responses")
