import csv
import os

FILE_NAME = "output/packets.csv"


def create_csv_file():
    os.makedirs("output", exist_ok=True)

    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Time",
                "Source IP",
                "Source Port",
                "Destination IP",
                "Destination Port",
                "Protocol",
                "Packet Length"
            ])


def save_packet(
    time,
    src_ip,
    src_port,
    dst_ip,
    dst_port,
    protocol,
    length
):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            time,
            src_ip,
            src_port,
            dst_ip,
            dst_port,
            protocol,
            length
        ])