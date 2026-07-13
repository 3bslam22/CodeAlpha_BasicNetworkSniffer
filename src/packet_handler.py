from datetime import datetime
from colorama import Fore, Style, init
from scapy.layers.inet import IP, TCP, UDP

from src.protocol import get_protocol_name
from src.logger import save_packet
from src.services import get_service

init(autoreset=True)

# Counters
packet_counter = 0
tcp_count = 0
udp_count = 0
icmp_count = 0


def process_packet(packet):
    global packet_counter, tcp_count, udp_count, icmp_count

    if packet.haslayer(IP):

        packet_counter += 1

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst
        protocol = get_protocol_name(packet[IP].proto)
        packet_length = len(packet)

        # Default Ports
        source_port = "-"
        destination_port = "-"
        source_service = "-"
        destination_service = "-"

        # Get Ports & Services
        if packet.haslayer(TCP):
            source_port = packet[TCP].sport
            destination_port = packet[TCP].dport
            source_service = get_service(source_port)
            destination_service = get_service(destination_port)

        elif packet.haslayer(UDP):
            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport
            source_service = get_service(source_port)
            destination_service = get_service(destination_port)

        # Count Protocols
        if protocol == "TCP":
            tcp_count += 1
            protocol_color = Fore.GREEN
        elif protocol == "UDP":
            udp_count += 1
            protocol_color = Fore.BLUE
        elif protocol == "ICMP":
            icmp_count += 1
            protocol_color = Fore.YELLOW
        else:
            protocol_color = Fore.WHITE

        print(Fore.CYAN + "=" * 70)
        print(Fore.MAGENTA + f"Packet #{packet_counter}")
        print(Fore.WHITE + f"Time                : {current_time}")
        print(Fore.GREEN + f"Source IP           : {source_ip}")
        print(Fore.GREEN + f"Source Port         : {source_port} ({source_service})")
        print(Fore.RED + f"Destination IP      : {destination_ip}")
        print(Fore.RED + f"Destination Port    : {destination_port} ({destination_service})")
        print(protocol_color + f"Protocol            : {protocol}")
        print(Fore.YELLOW + f"Packet Length       : {packet_length} Bytes")
        print(Fore.CYAN + "=" * 70)

        save_packet(
            current_time,
            source_ip,
            source_port,
            destination_ip,
            destination_port,
            protocol,
            packet_length
        )


def print_statistics():
    print("\n" + Fore.CYAN + "=" * 50)
    print(Fore.MAGENTA + "Capture Statistics")
    print(Fore.CYAN + "=" * 50)
    print(Fore.WHITE + f"Total Packets : {packet_counter}")
    print(Fore.GREEN + f"TCP Packets   : {tcp_count}")
    print(Fore.BLUE + f"UDP Packets   : {udp_count}")
    print(Fore.YELLOW + f"ICMP Packets  : {icmp_count}")
    print(Fore.CYAN + "=" * 50 + Style.RESET_ALL)