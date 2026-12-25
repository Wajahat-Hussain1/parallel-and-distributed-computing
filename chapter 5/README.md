# Chapter 5: Asynchronous Programming

## Overview
This program is an **Online Order Processor**. Before confirming an order, it checks the stock, verifies the payment and books the delivery. It uses Python's `asyncio` module to run these checks concurrently.

It demonstrates two concepts from Chapter 5: **Tasks** and **Futures**.

## The Problem
An online shop must complete three checks for every order. If they run one after another, the customer waits 1 + 3 + 2 = 6 seconds. Since no check depends on another, they can all wait at the same time, so the total is about 3 seconds (the longest check).

The delays are simulated with `asyncio.sleep()`. No real warehouse, bank or courier is contacted.

## Key Concepts Demonstrated

- **Coroutines (`async` / `await`):**
  A coroutine is a function that can pause at `await` and let other work run.

- **Tasks (`asyncio.create_task`):**
  Each check is wrapped in a task, which schedules it to run on the event loop. All three are in progress together.

- **Futures (`create_future`):**
  A future holds a result that is not ready yet. The program stores the final order status in it with `set_result()`.

- **Callbacks (`add_done_callback`):**
  `show_receipt` runs automatically once the future has a result.

## Execution Output
Running the script produces:

```text
=== Online Order Processor ===
Items: Keyboard, Mouse, Headset
Total with delivery: Rs. 6950

Checking stock...
Verifying payment...
Booking delivery...
Stock check done
Delivery booking done
Payment check done

=== Receipt ===
Order confirmed. Delivery in 2 days.

Time taken: 3.0 seconds
```

## Understanding the Execution Flow
1. The program calculates the total: 2500 + 1200 + 3000 + 250 = Rs. 6950.
2. Three tasks are created, and all three checks start.
3. They finish in order of their delays: stock (1s), delivery (2s), payment (3s).
4. All checks are collected with `await`. The balance (Rs. 10000) covers the total, so the order is confirmed.
5. Setting the future's result triggers the callback, which prints the receipt.

This is concurrency on a **single thread**. It saves time when a program is waiting, but it does not speed up heavy calculations.

## How to Run Locally
Requires Python 3.7 or newer. No extra libraries are needed.

```bash
cd "chapter 5"
python order_processor.py
```
