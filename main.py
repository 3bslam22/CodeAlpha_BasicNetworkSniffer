from src.sniffer import start_sniffing
from src.logger import create_csv_file


def main():

    create_csv_file()

    print("=" * 40)
    print("     Network Packet Sniffer")
    print("=" * 40)

    print("1. Capture All")
    print("2. Capture TCP")
    print("3. Capture UDP")
    print("4. Capture ICMP")

    choice = input("\nChoose an option (1-4): ")

    if choice == "1":
        start_sniffing(packet_count=10)

    elif choice == "2":
        start_sniffing(packet_count=10, protocol_filter="tcp")

    elif choice == "3":
        start_sniffing(packet_count=10, protocol_filter="udp")

    elif choice == "4":
        start_sniffing(packet_count=10, protocol_filter="icmp")

    else:
        print("Invalid Choice!")


if __name__ == "__main__":
    main()