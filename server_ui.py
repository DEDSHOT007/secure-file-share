import socket
from cryptography.fernet import Fernet
import tkinter as tk
from tkinter import messagebox
import datetime

def start_server():
    host = '127.0.0.1'
    port = 65432

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)

    status_label.config(text="Server listening... Waiting for connection.")
    conn, addr = server_socket.accept()
    status_label.config(text=f"Connection established with {addr}")

    # --- Step 1: Receive key ---
    key = conn.recv(1024)  # receive the key first
    cipher = Fernet(key)

    # --- Step 2: Receive file data ---
    chunks = []
    while True:
        part = conn.recv(4096)
        if not part:
            break
        chunks.append(part)
    encrypted_data = b''.join(chunks)

    # --- Step 3: Decrypt file ---
    decrypted_data = cipher.decrypt(encrypted_data)
    filename = f"received_file_{datetime.datetime.now().strftime('%H%M%S')}.txt"
    with open(filename, "wb") as f:
        f.write(decrypted_data)

    # --- Step 4: Log key ---
    with open("keys_log.txt", "a") as log:
        log.write(f"{datetime.datetime.now()} | Key: {key.decode()} | File: {filename}\n")

    messagebox.showinfo("Success", f"File received and decrypted successfully as '{filename}'")
    conn.close()

# Tkinter UI
root = tk.Tk()
root.title("Secure File Receiver (Server)")
root.geometry("400x200")

status_label = tk.Label(root, text="Click 'Start Server' to begin", wraplength=350)
status_label.pack(pady=20)

start_button = tk.Button(root, text="Start Server", command=start_server, bg="green", fg="white")
start_button.pack(pady=10)

root.mainloop()
