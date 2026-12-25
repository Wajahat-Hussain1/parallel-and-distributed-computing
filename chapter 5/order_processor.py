"""
Chapter 5: Asynchronous Programming
Problem: check an online order quickly by running all checks together.
Topics : asyncio Tasks and Futures
"""
import asyncio
import time

PRICES = {"Keyboard": 2500, "Mouse": 1200, "Headset": 3000}
DELIVERY_FEE = 250


async def check_stock(items):
    print("Checking stock...")
    await asyncio.sleep(1)  # pretend to ask the warehouse
    print("Stock check done")
    return all(item in PRICES for item in items)


async def verify_payment(balance, amount):
    print("Verifying payment...")
    await asyncio.sleep(3)  # pretend to ask the bank
    print("Payment check done")
    return balance >= amount


async def book_delivery():
    print("Booking delivery...")
    await asyncio.sleep(2)  # pretend to ask the courier
    print("Delivery booking done")
    return "2 days"


def show_receipt(future):
    """Callback: runs automatically when the future gets its result."""
    print(f"\n=== Receipt ===\n{future.result()}")


async def main():
    items = ["Keyboard", "Mouse", "Headset"]
    balance = 10000
    total = sum(PRICES[item] for item in items) + DELIVERY_FEE

    print("=== Online Order Processor ===")
    print(f"Items: {', '.join(items)}")
    print(f"Total with delivery: Rs. {total}\n")
    start = time.perf_counter()

    # A Future is an empty box that will hold the final answer
    order = asyncio.get_running_loop().create_future()
    order.add_done_callback(show_receipt)

    # TASKS: all three checks start and wait at the same time
    stock = asyncio.create_task(check_stock(items))
    payment = asyncio.create_task(verify_payment(balance, total))
    delivery = asyncio.create_task(book_delivery())

    in_stock = await stock
    paid = await payment
    delivery_time = await delivery

    if in_stock and paid:
        order.set_result(f"Order confirmed. Delivery in {delivery_time}.")
    else:
        order.set_result("Order rejected.")

    await asyncio.sleep(0)  # give the callback a chance to run
    print(f"\nTime taken: {time.perf_counter() - start:.1f} seconds")


if __name__ == "__main__":
    asyncio.run(main())
