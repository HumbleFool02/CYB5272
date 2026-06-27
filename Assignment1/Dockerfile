FROM ubuntu:latest

# Update package list and install security tools
RUN apt update && apt install -y \
    nmap \
    tshark \
    tcpdump \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /root

CMD ["/bin/bash"]
