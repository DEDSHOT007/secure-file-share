import socket
from cryptography.fernet import Fernet
import tkinter as tk
from tkinter import filedialog, messagebox
import datetime

current_key = None

def generate_key():
    global current_key
    current_key = Fernet.generate_key()
    with open("keys_log.txt", "a") as log:
        log.write(f"{datetime.datetime.now()} | Generated Key: {current_key.decode()}\n")
    messagebox.showinfo("Key Generated", f"New key generated:\n{current_key.decode()[:30]}...")

def send_file():
    global current_key
    if not current_key:
        messagebox.showwarning("No Key", "Please generate a key before sending a file.")
        return

    filename = filedialog.askopenfilename(title="Select a file to send")
    if not filename:
        return

    cipher = Fernet(current_key)
    with open(filename, "rb") as f:
        file_data = f.read()
    encrypted_data = cipher.encrypt(file_data)

    host = '127.0.0.1'
    port = 65432
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))

    # --- Step 1: Send key ---
    client_socket.sendall(current_key)

    # --- Step 2: Send encrypted file ---
    client_socket.sendall(encrypted_data)

    messagebox.showinfo("Success", f"File '{filename}' sent securely!")
    client_socket.close()

# Tkinter UI
root = tk.Tk()
root.title("Secure File Sender (Client)")
root.geometry("400x250")

label = tk.Label(root, text="Generate a key, then send file securely", wraplength=350)
label.pack(pady=20)

key_button = tk.Button(root, text="Generate Key", command=generate_key, bg="orange", fg="black")
key_button.pack(pady=10)

send_button = tk.Button(root, text="Send File", command=send_file, bg="blue", fg="white")
send_button.pack(pady=10)

root.mainloop()
