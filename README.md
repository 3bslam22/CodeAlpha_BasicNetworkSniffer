# 🛡️ Basic Network Sniffer

A simple and professional **Network Packet Sniffer** built with **Python** and **Scapy**.  
This project captures live network packets, analyzes their information, detects common services, and exports the captured data to a CSV file.

---

## 📸 Project Preview

### Project Structure
![Project Structure](assets/demo1.png)

### Packet Capture
![Packet Capture](assets/demo2.png)

### CSV Output
![CSV Output](assets/demo3.png)

---

## ✨ Features

- 📡 Capture live network packets
- 🔍 Filter packets (TCP, UDP, ICMP)
- 🌐 Display Source & Destination IP
- 🔌 Display Source & Destination Ports
- 📑 Detect common services (HTTP, HTTPS, DNS, SSH, FTP...)
- 📏 Display packet length
- 💾 Export captured packets to CSV
- 📊 Show capture statistics
- 🎨 Colored terminal output

---

## 📂 Project Structure

```text
CodeAlpha_BasicNetworkSniffer/
│
├── assets/
│   ├── demo1.png
│   ├── demo2.png
│   └── demo3.png
│
├── output/
│   └── packets.csv
│
├── src/
│   ├── logger.py
│   ├── packet_handler.py
│   ├── protocol.py
│   ├── services.py
│   └── sniffer.py
│
├── main.py
├── requirements.txt
├── LICENSE
├── README.md
└── .gitignore
```

---

## 🚀 Installation

```bash
git clone https://github.com/3bslam22/CodeAlpha_BasicNetworkSniffer.git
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

```text
==============================================================
Packet #1

Time                : 2026-07-18 18:25:31
Source IP           : 192.168.100.9
Source Port         : 53142 (Unknown)

Destination IP      : 142.250.184.78
Destination Port    : 443 (HTTPS)

Protocol            : TCP
Packet Length       : 74 Bytes
==============================================================
```

---

## 🛠 Technologies Used

- Python 3
- Scapy
- Colorama
- CSV

---

## 📈 Future Improvements

- GUI Interface
- Packet Search
- Live Traffic Dashboard
- Export to PDF
- Charts & Graphs
- Advanced Packet Filtering

---

## 👨‍💻 Author

**Ahmed Mohamed Abd Elsalam**

Faculty of Computers and Artificial Intelligence

GitHub: https://github.com/3bslam22