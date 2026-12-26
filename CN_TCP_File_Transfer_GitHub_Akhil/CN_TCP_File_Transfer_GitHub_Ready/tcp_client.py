import socket
import os
import struct

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5001


def start_client():
    file_path = input("Enter file path to send: ").strip().strip('"')

    if not os.path.isfile(file_path):
        print("Error: File does not exist.")
        return

    filename = os.path.basename(file_path)
    encoded_name = filename.encode("utf-8")

    if not encoded_name or len(encoded_name) > 65535:
        print("Error: Filename is too long or invalid.")
        return

    file_size = os.path.getsize(file_path)

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((SERVER_HOST, SERVER_PORT))
            client.sendall(struct.pack("!H", len(encoded_name)))
            client.sendall(encoded_name)
            client.sendall(struct.pack("!Q", file_size))

            with open(file_path, "rb") as input_file:
                while True:
                    data = input_file.read(4096)
                    if not data:
                        break
                    client.sendall(data)

            response = client.recv(1024).decode("utf-8")
            print(f"Server response: {response}")
            print("File transfer completed.")

    except (ConnectionRefusedError, OSError) as error:
        print(f"Connection/transfer error: {error}")


if __name__ == "__main__":
    start_client()
