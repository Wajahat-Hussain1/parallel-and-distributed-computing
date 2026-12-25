# Chapter 6: Distributed Computing

## Overview
This program is a small **Library System**. A client asks a server whether books are available, and students then borrow books from it.

It demonstrates two ways of communicating in a distributed system: **Sockets** and **Remote Objects** (using `Pyro5`, the successor to the `Pyro4` library used in the chapter).

## The Problem
The book records are kept on a server, while users work on a client. The client therefore has to send requests to the server and receive answers over a network connection.

To keep the project in one file, the server runs in a background thread and both sides communicate through `127.0.0.1` (the same computer). On a real network, the server and client would be separate programs on separate machines.

## Key Concepts Demonstrated

- **Client-Server Model:**
  The server waits for requests and the client sends them.

- **Sockets (`socket`):**
  The server uses `bind`, `listen` and `accept`. The client uses `connect`. Text is converted to bytes with `encode()` before sending and back with `decode()` after receiving.

- **Remote Objects (`Pyro5`):**
  The `Library` class is registered with a Pyro daemon. The client uses a proxy to call `borrow()` as if it were a local function, and Pyro handles the network communication.

## Execution Output
Running the script produces:

```text
=== Topic 1: Sockets ===
Client asks for : Python
Server replies  : Python: 2 copies available
Client asks for : Networks
Server replies  : Networks: 1 copies available
Client asks for : Databases
Server replies  : Databases: 0 copies available

=== Topic 2: Remote Objects (Pyro5) ===
Ali borrowed Python (1 left)
Sara borrowed Networks (0 left)
Sorry Ahmed, Networks is not available
```

## Understanding the Execution Flow
1. The socket server starts and the client asks about three books, using a new connection for each one.
2. The server looks up each title and sends back the number of copies.
3. The Pyro server then starts and registers the `Library` object.
4. Ali borrows the Python book and Sara borrows the last Networks book.
5. Ahmed asks for Networks, but no copies are left, so the request is refused.
6. The server is shut down and the program ends.

## Sockets vs Remote Objects

| Sockets | Remote Objects |
|---|---|
| Send and receive raw bytes | Call methods on an object |
| You design the message format | Pyro handles the message format |
| Built into Python | Needs the Pyro5 library |

## How to Run Locally
```bash
pip install Pyro5
cd "chapter 6"
python library_system.py
```
