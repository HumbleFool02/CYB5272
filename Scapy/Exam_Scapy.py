from scapy.all import *

target_ip = "192.168.1.1"  # Replace with your IP
arp_request = ARP(pdst=target_ip)
send(arp_request)