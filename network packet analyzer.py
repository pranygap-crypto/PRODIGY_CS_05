import psutil
import socket

print("Network Packet Analyzer")
print("-" * 40)

hostname = socket.gethostname()
ip = socket.gethostbyname(hostname)

print("Host Name :", hostname)
print("IP Address:", ip)

net = psutil.net_io_counters()

print("\nNetwork Statistics")
print("Bytes Sent     :", net.bytes_sent)
print("Bytes Received :", net.bytes_recv)
print("Packets Sent   :", net.packets_sent)
print("Packets Received:", net.packets_recv)