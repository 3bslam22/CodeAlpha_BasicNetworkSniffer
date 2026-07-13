from scapy.all import sniff
from src.packet_handler import process_packet, print_statistics


def start_sniffing(packet_count=10, protocol_filter=None):

    print("\nNetwork Sniffer Started...")
    print(f"Capturing {packet_count} packets...\n")

    if protocol_filter:
        sniff(
            prn=process_packet,
            count=packet_count,
            filter=protocol_filter
        )
    else:
        sniff(
            prn=process_packet,
            count=packet_count
        )

    print("\nCapture Finished.")

    print_statistics()