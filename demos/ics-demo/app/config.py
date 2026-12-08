"""Connection settings, read from the environment. Shared by the plant and the scada client.

The broker credentials come from the environment, never a default in code. `MQTT_TLS=1`
switches a client from the plaintext listener to the TLS one and makes it verify the broker
against the lab CA — the single difference between the vulnerable and the safe stack.
"""
from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class MqttConfig:
    """Where the broker is, who the client is, and whether the link is encrypted."""

    host: str
    port: int
    username: str
    password: str
    tls: bool
    ca_cert: str
    client_id: str

    @classmethod
    def from_env(cls, client_id: str) -> MqttConfig:
        """Reads the connection settings for a client with the given id."""
        tls = os.environ.get("MQTT_TLS", "0") == "1"
        return cls(
            host=os.environ.get("MQTT_BROKER", "ics-broker"),
            port=int(os.environ.get("MQTT_PORT", "8883" if tls else "1883")),
            username=os.environ.get("MQTT_USERNAME", ""),
            password=os.environ.get("MQTT_PASSWORD", ""),
            tls=tls,
            ca_cert=os.environ.get("MQTT_CA_CERT", "/certs/ca.crt"),
            client_id=client_id,
        )
