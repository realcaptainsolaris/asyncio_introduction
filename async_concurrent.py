# file: async_concurrent.py
import asyncio
import time
import httpx

URLS: list[str] = ["https://httpbin.org/delay/1" for _ in range(10)]


async def download_async(url: str, client: httpx.AsyncClient) -> int:
    """
    Perform a non-blocking HTTP GET request.

    Args:
        url: The target URL.
        client: Shared asynchronous HTTP client.

    Returns:
        HTTP status code.
    """
    print(f"Starting download: {url}")
    response = await client.get(url)
    return response.status_code


async def downloader_async() -> list[int]:
    """
    Concurrent asynchronous downloader.

    Returns:
        List of HTTP status codes.
    """
    async with httpx.AsyncClient() as client:
        # Create coroutine objects
        tasks: list[asyncio.Task[int]] = [
            asyncio.create_task(download_async(url, client)) for url in URLS
        ]

        # Await completion of all tasks
        results: list[int] = await asyncio.gather(*tasks)
        return results


if __name__ == "__main__":
    start: float = time.perf_counter()
    results = asyncio.run(downloader_async())
    print(f"Results: {results}")
    end: float = time.perf_counter()
    print(f"Async time (concurrent): {end - start:.2f}s")
