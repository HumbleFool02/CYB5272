FROM ubuntu:latest

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        nmap \
        hydra \
        john \
        wireshark \
        tshark \
        net-tools \
        nano \
        git \
        binwalk \
        sleuthkit \
        python3-pip \
        python3-venv \
        python3-dev \
        sudo && \
    echo "root ALL=(ALL) NOPASSWD: ALL" >> /etc/sudoers && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

RUN git clone --depth=1 https://github.com/trustedsec/social-engineer-toolkit.git /opt/social-engineer-toolkit

RUN python3 -m venv /opt/venv && \
    /opt/venv/bin/pip install --upgrade pip

WORKDIR /opt/social-engineer-toolkit

RUN /opt/venv/bin/python3 setup.py install


CMD ["/bin/bash"]