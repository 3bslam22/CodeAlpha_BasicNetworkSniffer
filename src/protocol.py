PROTOCOLS = {
    1: "ICMP",
    6: "TCP",
    17: "UDP"
}


def get_protocol_name(protocol_number):
    return PROTOCOLS.get(protocol_number, "Unknown")