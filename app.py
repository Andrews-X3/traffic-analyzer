from scapy.all import sniff, IP, TCP, UDP, ICMP
from collections import Counter
import database

total_packets = 0
protocol_counter = Counter()
src_ip_counter = Counter()
dst_ip_counter = Counter()

def get_protocol(packet):
    if TCP in packet:
        return "TCP"
    elif UDP in packet:
        return "UDP"
    elif ICMP in packet:
        return "ICMP"
    else:
        return "OUTRO"

def analyze_packet(packet):
    global total_packets

    if IP in packet:
        total_packets += 1

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = get_protocol(packet)
        size = len(packet)

        protocol_counter[protocol] += 1
        src_ip_counter[src_ip] += 1
        dst_ip_counter[dst_ip] += 1

        database.insert_packet(src_ip, dst_ip, protocol, size)
        print_stats()

def print_stats():
    print("\n===== Estatísticas de Tráfego =====")
    print(f"Total de pacotes capturados: {total_packets}")
    print("Pacotes por protocolo:", dict(protocol_counter))
    print("Top 5 IPs de origem:", src_ip_counter.most_common(5))
    print("Top 5 IPs de destino:", dst_ip_counter.most_common(5))

def start_capture():
    print("Capturando pacotes (interface padrão)...")
    sniff(prn=analyze_packet, store=False)


if __name__ == "__main__":
    database.create_table()
    start_capture()
