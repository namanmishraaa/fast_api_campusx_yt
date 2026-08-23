import asyncio
import time
import functools


def time_spend(func):
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = await func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(elapsed)
        return result

    return wrapper
    
    


@time_spend
async def task1():
    print("Task 1 started")
    await asyncio.sleep(3)
    print("Task 1 finished")

@time_spend
async def task2():
    print("Task 2 started")
    await asyncio.sleep(1)
    print("Task 2 finished")

async def main():
    await asyncio.gather(task1(), task2())  # Runs both tasks together

asyncio.run(main())