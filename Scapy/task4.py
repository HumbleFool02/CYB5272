from scapy.all import ARP, Ether, srp

# (b) Set the network range 
target_ip = "192.168.1.1/24"

# (a) Create an ARP packet 
arp = ARP(pdst=target_ip)

# (c) Create an Ethernet frame (d) Set the destination to broadcast 
ether = Ether(dst="ff:ff:ff:ff:ff:ff")

# (e) Combine the Ethernet frame and ARP packet
packet = ether / arp

# (f) Send the packet to the network and capture the responses
result = srp(packet, timeout=2, verbose=False)[0]

# (g) Print IP and MAC addresses from the response packets
print("IP Address\t\tMAC Address")
print("-" * 40)
for sent, received in result:
    print(f"{received.psrc}\t\t{received.hwsrc}")