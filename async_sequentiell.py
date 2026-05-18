# file: async_sequential.py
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
    Sequential asynchronous downloader.

    Note:
        Despite being async, this function is still sequential due to awaiting each call.

    Returns:
        List of HTTP status codes.
    """
    results: list[int] = []
    async with httpx.AsyncClient() as client:
        for url in URLS:
            results.append(await download_async(url, client))
    return results


if __name__ == "__main__":
    start: float = time.perf_counter()
    result = asyncio.run(downloader_async())
    print(f"Results: {result}")
    end: float = time.perf_counter()
    print(f"Async time (sequential): {end - start:.2f}s")
