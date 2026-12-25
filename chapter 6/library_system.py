"""
Chapter 6: Distributed Computing
Problem: let a library user check for a book and borrow it from a server.
Topics : Sockets and Remote Objects (Pyro5)
"""
import socket
import threading

import Pyro5.api

HOST = "127.0.0.1"  # this computer
books = {"Python": 2, "Networks": 1, "Databases": 0}  # copies available


# ---------- Topic 1: Sockets (check availability) ----------

def socket_server(server, requests):
    """Receives a book name and sends back the number of copies."""
    for _ in range(requests):
        connection, _address = server.accept()
        with connection:
            title = connection.recv(1024).decode()
            reply = f"{title}: {books.get(title, 0)} copies available"
            connection.sendall(reply.encode())


def ask_server(port, title):
    """Client: connects, sends the book name and reads the reply."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, port))
        client.sendall(title.encode())
        return client.recv(1024).decode()


def socket_demo():
    print("=== Topic 1: Sockets ===")
    titles = ["Python", "Networks", "Databases"]

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((HOST, 0))  # 0 means: pick any free port
        server.listen()
        port = server.getsockname()[1]

        thread = threading.Thread(target=socket_server,
                                  args=(server, len(titles)))
        thread.start()

        for title in titles:
            print(f"Client asks for : {title}")
            print(f"Server replies  : {ask_server(port, title)}")

        thread.join()


# ---------- Topic 2: Remote Objects (borrow a book) ----------

@Pyro5.api.expose
class Library:
    """The client can call these methods from outside the server."""

    def borrow(self, student, title):
        if books.get(title, 0) == 0:
            return f"Sorry {student}, {title} is not available"
        books[title] -= 1
        return f"{student} borrowed {title} ({books[title]} left)"


def remote_object_demo():
    print("\n=== Topic 2: Remote Objects (Pyro5) ===")
    daemon = Pyro5.api.Daemon(host=HOST)  # the server
    uri = daemon.register(Library)        # address of the remote object

    thread = threading.Thread(target=daemon.requestLoop)
    thread.start()

    # The proxy lets the client call server methods like local ones
    with Pyro5.api.Proxy(uri) as library:
        print(library.borrow("Ali", "Python"))
        print(library.borrow("Sara", "Networks"))
        print(library.borrow("Ahmed", "Networks"))

    daemon.shutdown()
    thread.join()
    daemon.close()


if __name__ == "__main__":
    socket_demo()
    remote_object_demo()
