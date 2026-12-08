# The attacker's container. It is not hardened: it keeps the capabilities compose.yaml
# gives it, and it lives only on the internal lab network. Add the tools your attack needs
# to the install line.
FROM debian:13-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

COPY scripts/ /attack/
WORKDIR /attack
CMD ["bash"]
