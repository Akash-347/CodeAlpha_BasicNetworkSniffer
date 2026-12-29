import sys
from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw

def packet_callback(packet):
    """
    Callback function executed for each captured packet.
    Extracts and displays IP, protocol, and payload details.
    """
    # Check if the packet has an IP layer
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol_num = packet[IP].proto

        # Identify protocol type
        if packet.haslayer(TCP):
            protocol = "TCP"
        elif packet.haslayer(UDP):
            protocol = "UDP"
        elif packet.haslayer(ICMP):
            protocol = "ICMP"
        else:
            protocol = f"Other ({protocol_num})"

        print("=" * 60)
        print(f"[+] Packet Captured:")
        print(f"    Source IP     : {src_ip}")
        print(f"    Destination IP: {dst_ip}")
        print(f"    Protocol      : {protocol}")

        # Display TCP/UDP Port Information if available
        if packet.haslayer(TCP):
            print(f"    Source Port   : {packet[TCP].sport}")
            print(f"    Dest Port     : {packet[TCP].dport}")
        elif packet.haslayer(UDP):
            print(f"    Source Port   : {packet[UDP].sport}")
            print(f"    Dest Port     : {packet[UDP].dport}")

        # Extract and print payload data if present
        if packet.haslayer(Raw):
            payload = packet[Raw].load
            print(f"    Payload (Raw) : {payload[:100]}")  # Display first 100 bytes
        else:
            print("    Payload       : [No Raw Payload]")

def start_sniffer(interface=None, count=0):
    """
    Starts packet sniffing.
    - interface: Specific network interface (e.g., 'eth0', 'wlan0'). None captures on default.
    - count: Number of packets to capture. 0 means continuous capture.
    """
    print(f"[*] Starting Network Sniffer... Press Ctrl+C to stop.")
    try:
        sniff(iface=interface, prn=packet_callback, store=False, count=count)
    except KeyboardInterrupt:
        print("\n[*] Sniffer stopped by user.")
    except PermissionError:
        print("[!] Error: Permission denied. Please run the script as Root/Administrator.")
    except Exception as e:
        print(f"[!] Error occurred: {e}")

if __name__ == "__main__":
    # Start sniffing on the default network interface
    start_sniffer()