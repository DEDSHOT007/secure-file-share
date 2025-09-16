# 🔐 Secure File Sharing System  

## 📌 About Project  
The **Secure File Sharing System** is a Python-based client–server application that enables **encrypted file transfer over a network**. Each transfer uses a **new symmetric key (AES via Fernet)**, ensuring confidentiality and integrity. A simple **Tkinter-based UI** allows users to generate keys, send files, and track key usage in a **Key Manager** log.  

This project demonstrates concepts of **network programming, cryptography, GUI design, and cybersecurity**, making it an excellent showcase of secure system design.  

---

## 🚀 Features  
- **Per-Transfer Encryption** – A fresh AES key is generated for each file transfer.  
- **Key Manager** – Logs keys, timestamps, and associated files for auditability.  
- **Client–Server Model** – Built using Python sockets for reliable communication.  
- **Tkinter UI** – User-friendly interface for file sharing and key generation.  
- **Cross-Platform** – Works on Windows, Linux, and macOS.  

---

## 📂 Project Structure  
```
secure-file-share/
├── client_ui.py        # Client-side GUI: generate keys + send files
├── server_ui.py        # Server-side GUI: receive + decrypt + log
├── keys_log.txt        # Auto-created log of generated/used keys
└── test_files/         # Sample files for testing
    └── test.txt
```

---

## 🛠️ Installation & Setup  

1. **Clone Repository**  
```bash
git clone https://github.com/yourusername/secure-file-share.git
cd secure-file-share
```

2. **Create Virtual Environment**  
```bash
python -m venv venv
```

3. **Activate Environment**  
- Windows (PowerShell):  
```powershell
venv\Scripts\Activate.ps1
```
- Linux/macOS:  
```bash
source venv/bin/activate
```

4. **Install Dependencies**  
```bash
pip install cryptography
```

---

## ▶️ Usage  

### Start the Server  
```bash
python server_ui.py
```
- Click **Start Server** in the UI.  
- Server will listen for incoming connections.  

### Start the Client  
```bash
python client_ui.py
```
- Click **Generate Key** → creates a fresh key (logged in `keys_log.txt`).  
- Click **Send File** → choose a file to encrypt and send.  

### Result  
- Server receives the key + encrypted file.  
- File is decrypted and saved as `received_file_<timestamp>.txt`.  
- Keys + file info are logged in `keys_log.txt`.  

---

## 📖 Example Log (`keys_log.txt`)  
```
2025-09-16 19:32:45 | Generated Key: dH2q5...V4w=
2025-09-16 19:32:47 | Key: dH2q5...V4w= | File: received_file_193247.txt
```

---

## 📌 Future Improvements  
- Multi-client support with threading  
- Transfer of metadata (filename, size)  
- User authentication for secure sessions  
- TLS encryption in addition to Fernet  
- Progress bar for large file transfers  

---

## 👨‍💻 Skills Demonstrated  
- **Python Sockets** (TCP communication)  
- **Cryptography** (AES encryption via Fernet)  
- **Cybersecurity Principles** (confidentiality, integrity, session keys)  
- **GUI Development** (Tkinter)  
- **System Design Thinking**  
