# file: sync_downloader.py
import time
import requests

URLS: list[str] = ["https://httpbin.org/delay/1" for _ in range(10)]


def download(url: str) -> int:
    """
    Perform a blocking HTTP GET request.

    Args:
        url: The target URL.

    Returns:
        HTTP status code of the response.
    """
    response = requests.get(url)
    return response.status_code


def downloader() -> list[int]:
    """
    Sequentially download all URLs.

    Returns:
        List of HTTP status codes.
    """
    results: list[int] = []
    for url in URLS:
        results.append(download(url))
    return results


if __name__ == "__main__":
    start: float = time.perf_counter()
    downloader()
    end: float = time.perf_counter()
    print(f"Sync time: {end - start:.2f}s")
