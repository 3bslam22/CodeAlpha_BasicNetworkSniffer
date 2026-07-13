# 🛡️ Basic Network Sniffer

A simple and professional Network Packet Sniffer built with Python and Scapy.

## 📌 Features

- Capture live network packets
- Filter packets (TCP, UDP, ICMP)
- Display:
  - Source IP
  - Destination IP
  - Source Port
  - Destination Port
  - Protocol
  - Packet Length
- Detect common services (HTTP, HTTPS, DNS, SSH, FTP...)
- Save captured packets to CSV
- Packet statistics
- Colored terminal output

---

## 📂 Project Structure

```
CodeAlpha_BasicNetworkSniffer/
│
├── assets/
├── output/
├── src/
│   ├── logger.py
│   ├── packet_handler.py
│   ├── protocol.py
│   ├── services.py
│   └── sniffer.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

```bash
git clone <repository-url>
cd CodeAlpha_BasicNetworkSniffer
pip install -r requirements.txt
```

---

## ▶️ Run

```bash
python main.py
```

---

## 📊 Example Output

```
Packet #1

Source IP        : 192.168.1.5
Source Port      : 51422 (Unknown)

Destination IP   : 142.250.184.78
Destination Port : 443 (HTTPS)

Protocol         : TCP
Packet Length    : 74 Bytes
```

---

## 🛠 Technologies

- Python 3
- Scapy
- Colorama
- CSV

---

## 👨‍💻 Author

Ahmed Mohamed Abd Elsalam
Faculty of Computers and Artificial Intelligence