#Synchronous Programming
import time
def task1():
    print("Task 1 started")
    time.sleep(3)
    print("Task 1 completed")

def task2():
    print("Task 2 started")
    time.sleep(2)
    print("Task 2 completed")

task1()
task2()

# Async Programming
'''
In normal (synchronous) Python, code runs one line at a time. If your program makes a network request or queries a database that
takes 2 seconds, the entire program sits idle waiting for that response. Asynchronous programming (asyncio) lets a single thread
pause a waiting task and switch to other work in the meantime—making it ideal for I/O-bound operations like API calls,
 web scraping, and database queries.
'''
#Instead of waiting for Task 1 to finish, Python can run Task 2 while Task 1 is waiting.
# This is called concurrency.

'''
Core Building Blocks: async, await, and asyncio.run()
async def: Defines a coroutine (a function that can be paused and resumed). Calling it returns a coroutine object rather than running it immediately.

await: Pauses the current coroutine until the awaited operation finishes, handing control back to Python's event loop so other tasks can run.

asyncio.run(): Starts the event loop, runs your top-level coroutine, and closes the loop when finished.

Important distinction:
- Synchronous: Tasks execute sequentially.
- Asynchronous: Tasks can make progress without blocking each other while waiting.
- Concurrent: Multiple tasks make progress during overlapping periods.
- Parallel: Multiple operations execute literally at the same time, typically using multiple CPU cores.
Asynchronous programming generally provides concurrency, not automatic parallel execution.
'''
import asyncio

async def fetch_data(source: str) -> str:
    print(f"Starting fetch from {source}...")
    await asyncio.sleep(2)  # Simulates a 2-second network delay (non-blocking)
    print(f"Finished fetch from {source}!")
    return f"Data from {source}"

async def main():
    result = await fetch_data("API_1")
    print(result)

asyncio.run(main())

'''
asyncio.sleep() is different from time.sleep().
- time.sleep(2) blocks the executing thread.
- await asyncio.sleep(2) allows the event loop to execute other tasks while this coroutine waits.
'''

# 2. Running Tasks Concurrently (asyncio.gather)
# A common beginner mistake is awaiting coroutines one after another—which still runs them sequentially:

# Sequential: takes ~4 seconds total
async def main_slow():
    r1 = await fetch_data("API_1")  # Waits 2s
    r2 = await fetch_data("API_2")  # Waits another 2s

asyncio.run(main_slow())

'''
Understanding the Event Loop:
This is probably the most important concept in asynchronous Python.
The Event Loop is responsible for scheduling and managing asynchronous tasks.

Think of it as a manager who coordinates multiple tasks.
'''