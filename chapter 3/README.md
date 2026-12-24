# Process-Based Parallelism in Python

This project covers two topics from Chapter 3 of Parallel and Distributed Computing,
using Python's built-in `multiprocessing` module.

1. Process Pool
2. Communication between processes using a Queue

## How to run

Requires Python 3.6 or newer. No extra libraries are needed.

    python parallel_demo.py

## Topic 1: Process Pool

A process pool is a fixed group of worker processes that share a list of tasks.

**How it works**

1. `multiprocessing.Pool(processes=4)` starts 4 worker processes.
2. `pool.map(square, numbers)` divides 8 numbers among the workers.
3. Each worker squares a number. When it is free, it takes more work.
4. `map` returns the results in the same order as the input.

Each task waits 0.5 seconds. One after another, 8 tasks would take about 4 seconds.
With 4 workers they take about 1 second, plus the time needed to start the processes.
The order of the "calculated" messages can change between runs.

## Topic 2: Queue (Producer - Consumer)

Processes do not share normal variables, so they need a way to send data.
A `multiprocessing.Queue` is a safe first-in, first-out channel between processes.

**How it works**

1. The producer process puts the numbers 1 to 5 into the queue.
2. The consumer process takes them out with `queue.get()`, which waits if the queue is empty.
3. After the last item, the producer puts `None` into the queue.
4. When the consumer receives `None`, it stops.
5. `join()` makes the main program wait for both processes to finish.

## Key difference

| Process Pool | Queue |
|---|---|
| Splits many similar tasks among workers | Passes data from one process to another |
| Results are returned by `map` | Data is read with `get` |

## Why `if __name__ == "__main__":` is used

On Windows, each new process imports the file again. This condition stops the child
processes from starting the demos again.
