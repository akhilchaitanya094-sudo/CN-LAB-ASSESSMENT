# TCP-Based Client–Server File Transfer

A Python socket programming lab demonstrating TCP file transfer from a client to a server.

## Project structure

```text
CN_TCP_File_Transfer/
├── tcp_server.py
├── tcp_client.py
├── sample.txt
├── received_files/
├── screenshots/
└── CN_TCP_File_Transfer_Lab_Record_Manoj.docx
```

## Requirements

- Python 3
- Windows, Linux, or macOS
- No third-party Python packages are required (uses Python standard library only).

## Run locally on one computer

1. Open a terminal in this project folder.
2. Start the server:

   ```bash
   python tcp_server.py
   ```

3. Keep the server running. Open a second terminal in the same folder.
4. Start the client:

   ```bash
   python tcp_client.py
   ```

5. At the prompt, enter the full path to `sample.txt`, or use its absolute path.
6. The server saves the received file in `received_files/`.

The client uses `127.0.0.1` for a same-computer demonstration. The server listens on
`0.0.0.0` at TCP port `5001`.

## Verify the received file on Windows PowerShell

```powershell
Get-Content .\received_files\sample.txt
Get-FileHash .\sample.txt
Get-FileHash .\received_files\sample.txt
```

Matching SHA-256 values indicate that the file contents match.

## Protocol overview

The client sends:
1. Filename length as an unsigned 2-byte integer (`!H`).
2. UTF-8 filename bytes.
3. File size as an unsigned 8-byte integer (`!Q`).
4. File contents in blocks of up to 4096 bytes.

TCP is a byte stream, so the server uses `receive_exact()` to collect complete fixed-size
header fields. The server then reads the declared file size before sending a confirmation.

## LAN testing

For a second computer on the same trusted local network, change `SERVER_HOST` in
`tcp_client.py` to the server computer's LAN IPv4 address. Allow inbound TCP port 5001
through the server computer's firewall if needed. Do not expose this basic demonstration
server directly to the public internet.

## Evidence and lab record

The `screenshots/` directory contains the execution evidence shared for this practical.
The Word lab record includes the written programs, algorithms, function explanations,
and output screenshots.

**Source note:** The included Python listings are a clean transcription reconstructed
from the program details shared in the conversation. Compare them with the local
`tcp_server.py` and `tcp_client.py` files before submission if an exact source match
is required.
