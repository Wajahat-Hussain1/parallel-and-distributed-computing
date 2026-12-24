"""
Chapter 3: Process-Based Parallelism
Topic 1: Process Pool
Topic 2: Communication between processes using a Queue
"""
import multiprocessing
import time


# ---------- Topic 1: Process Pool ----------

def square(number):
    """Runs inside a worker process."""
    worker = multiprocessing.current_process().name
    time.sleep(0.5)  # pretend this is heavy work
    print(f"{worker} calculated {number} x {number}\n", end="", flush=True)
    return number * number


def pool_demo():
    print("=== Topic 1: Process Pool ===")
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]

    start = time.time()
    # 4 worker processes share the 8 tasks
    with multiprocessing.Pool(processes=4) as pool:
        results = pool.map(square, numbers)

    print("Input  :", numbers)
    print("Output :", results)
    print(f"Time taken: {time.time() - start:.2f} seconds\n")


# ---------- Topic 2: Queue (Producer - Consumer) ----------

def producer(queue):
    """Creates items and puts them into the queue."""
    for item in range(1, 6):
        queue.put(item)
        print(f"Producer added item {item}", flush=True)
        time.sleep(0.5)
    queue.put(None)  # signal that there are no more items


def consumer(queue):
    """Takes items out of the queue until it receives None."""
    while True:
        item = queue.get()  # waits until an item is available
        if item is None:
            break
        print(f"Consumer received item {item}", flush=True)
    print("Consumer finished")


def queue_demo():
    print("=== Topic 2: Queue (Producer - Consumer) ===")
    queue = multiprocessing.Queue()

    p = multiprocessing.Process(target=producer, args=(queue,))
    c = multiprocessing.Process(target=consumer, args=(queue,))

    p.start()
    c.start()
    p.join()  # wait for both processes to finish
    c.join()


# Required on Windows so child processes do not re-run the demos
if __name__ == "__main__":
    pool_demo()
    queue_demo()
