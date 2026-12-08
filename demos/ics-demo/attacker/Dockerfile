# The attacker's box: Kali Linux with the reconnaissance and MQTT tools the IBIS pentest used.
# It is deliberately NOT hardened and runs with raw-socket capabilities, because sniffing
# and ARP spoofing need them. It never publishes a port and lives only on the lab network.
FROM kalilinux/kali-rolling:latest

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      iproute2 iputils-ping \
      nmap \
      tshark tcpdump \
      dsniff ettercap-text-only \
      mosquitto-clients \
      ca-certificates \
    && rm -rf /var/lib/apt/lists/*

COPY scripts/ /recon/
RUN chmod +x /recon/*.sh
WORKDIR /recon
CMD ["/bin/bash"]
