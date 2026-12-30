# Basic Network Sniffer - CodeAlpha Internship Task 1

## Overview
This repository contains a Python-based **Basic Network Sniffer** developed as part of the CodeAlpha Cybersecurity Internship. The project demonstrates packet capturing, analyzing packet headers, identifying protocols, and inspecting raw payloads to understand network data flow.

---

## Features
- Captures live network packets using the `scapy` library.
- Extracts key packet details:
  - **Source IP Address**
  - **Destination IP Address**
  - **Protocol Type** (TCP, UDP, ICMP)
  - **Source & Destination Ports**
  - **Raw Payload Data**
- Clean, structured console output for real-time traffic analysis.

---

## Prerequisites
- **Python 3.x** installed on your system.
- Administrative/Root privileges (required for raw packet socket creation).
- **Npcap** (Windows users only): Required by Scapy to capture network interfaces. Download it from [[link removed]]([link removed]).

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Akash-347/CodeAlpha_BasicNetworkSniffer.git
   cd CodeAlpha_BasicNetworkSniffer

Install required dependencies:
pip install scapy

Usage---
Run on Windows (as Administrator):
Open Command Prompt / PowerShell as Administrator and run:
python sniffer.py
Run on Linux / macOS:
Run the script using sudo:
sudo python3 sniffer.py
To stop the sniffer, press Ctrl + C.

Code Explanation--
sniff(): Listens continuously to active network interfaces.
packet.haslayer(IP): Filters and extracts network layer information (Source & Destination IPs).
packet.haslayer(TCP / UDP / ICMP): Identifies transport layer protocols and ports.
Raw: Captures and logs the payload content included in the packet.

Disclaimer
Educational Purpose Only: This tool is created strictly for educational purposes and cybersecurity learning. Unauthorized sniffing on networks without explicit consent is illegal and violates ethical standards.

Author
Name: Akash Chaurasia
Internship Domain: Cyber Security
Organization: CodeAlpha
