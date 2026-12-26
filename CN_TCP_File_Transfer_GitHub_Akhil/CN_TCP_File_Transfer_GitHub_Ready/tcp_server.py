import socket
import os
import struct

HOST = "0.0.0.0"
PORT = 5001
SAVE_DIR = "received_files"


def receive_exact(conn, size):
    """Receive exactly 'size' bytes or raise an error if the client disconnects."""
    data = b""
    while len(data) < size:
        chunk = conn.recv(size - len(data))
        if not chunk:
            raise ConnectionError("Client disconnected unexpectedly")
        data += chunk
    return data


def start_server():
    os.makedirs(SAVE_DIR, exist_ok=True)
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"Server listening on port {PORT}...")

        while True:
            conn, address = server.accept()
            print(f"\nConnected by: {address}")

            try:
                with conn:
                    name_length = struct.unpack("!H", receive_exact(conn, 2))[0]
                    if name_length == 0:
                        raise ValueError("Invalid filename length")

                    filename = receive_exact(conn, name_length).decode("utf-8")
                    filename = os.path.basename(filename)
                    file_size = struct.unpack("!Q", receive_exact(conn, 8))[0]
                    save_path = os.path.join(SAVE_DIR, filename)

                    remaining = file_size
                    with open(save_path, "wb") as output_file:
                        while remaining > 0:
                            chunk = conn.recv(min(4096, remaining))
                            if not chunk:
                                raise ConnectionError(
                                    "Client disconnected during file transfer"
                                )
                            output_file.write(chunk)
                            remaining -= len(chunk)

                    print(f"File received: {filename}")
                    print(f"File size: {file_size} bytes")
                    conn.sendall(b"File received successfully")

            except (ConnectionError, OSError, ValueError, UnicodeDecodeError) as error:
                print(f"Transfer error: {error}")

    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.close()


if __name__ == "__main__":
    start_server()
