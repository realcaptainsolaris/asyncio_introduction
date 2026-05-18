# file: semaphore_demo.py
# run: uv run python semaphore_demo.py
import asyncio

sem: asyncio.Semaphore = asyncio.Semaphore(2)


async def worker(name: str) -> None:
    """
    Simulate constrained resource usage.
    Args:
        name: Worker identifier.
    """
    async with sem:
        print(f"{name} acquired")
        await asyncio.sleep(1)
        print(f"{name} released")


async def main() -> None:
    tasks = [asyncio.create_task(worker(f"task-{i}")) for i in range(5)]
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
