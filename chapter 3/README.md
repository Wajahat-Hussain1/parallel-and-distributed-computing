# Chapter 3: Process-Based Parallelism

## Overview
This script demonstrates two building blocks of **process-based parallelism** in Python using the `multiprocessing` module: a **Process Pool** and a **Producer-Consumer pipeline** built on `multiprocessing.Queue`.

The first demo splits a batch of calculations among several worker processes. The second passes data from one running process to another. Each process has its own memory, which is why a dedicated channel is needed to exchange data.

## Key Concepts Demonstrated

- **Worker Reuse (`multiprocessing.Pool`):**
  Instead of creating a new process for every task, the pool starts 4 worker processes and reuses them for all 8 tasks. `pool.map()` distributes the inputs and returns the results in the original order.

- **Inter-Process Communication (`multiprocessing.Queue`):**
  Processes do not share normal Python variables. The producer sends data with `.put()` and the consumer receives it with `.get()`, which waits while the queue is empty.

- **Graceful Shutdown (Sentinel Value):**
  After the last item, the producer puts `None` into the queue. When the consumer receives it, it leaves its `while True:` loop and finishes cleanly.

- **Waiting for Completion (`join`):**
  The main program calls `join()` on the producer and consumer, so it waits until both processes have finished.

- **Safe Process Startup (`if __name__ == "__main__":`):**
  Windows starts each new process by importing the script again. This condition stops child processes from re-running the demos.

## Execution Output
Running the script on Windows produced:

```text
=== Topic 1: Process Pool ===
SpawnPoolWorker-2 calculated 1 x 1
SpawnPoolWorker-3 calculated 2 x 2
SpawnPoolWorker-4 calculated 3 x 3
SpawnPoolWorker-1 calculated 4 x 4
SpawnPoolWorker-2 calculated 5 x 5
SpawnPoolWorker-3 calculated 6 x 6
SpawnPoolWorker-4 calculated 7 x 7
SpawnPoolWorker-1 calculated 8 x 8
Input  : [1, 2, 3, 4, 5, 6, 7, 8]
Output : [1, 4, 9, 16, 25, 36, 49, 64]
Time taken: 1.45 seconds

=== Topic 2: Queue (Producer - Consumer) ===
Producer added item 1
Consumer received item 1
Producer added item 2
Consumer received item 2
Producer added item 3
Consumer received item 3
Producer added item 4
Consumer received item 4
Producer added item 5
Consumer received item 5
Consumer finished
```

## Understanding the Execution Flow
- **Task Distribution:** The names `SpawnPoolWorker-1` to `SpawnPoolWorker-4` show that 4 separate processes handled the 8 tasks, two each in this run. "Spawn" refers to the way Windows starts new processes.
- **Speed-Up:** Each task sleeps for 0.5 seconds, so running them one by one would take about 4 seconds. The pool finished in 1.45 seconds, including the time needed to start the workers.
- **Data Handoff:** The producer adds an item every 0.5 seconds, and the consumer receives each one from the queue.
- **Graceful Exit:** After item 5, the producer sends `None`. The consumer prints `Consumer finished` and stops.

The order of messages from different processes can change between runs.

## How to Run Locally
Open your terminal (cmd), go to the repository folder, and run:

```bash
cd "chapter 3"
python parallel_demo.py
```
