"""A thin wrapper over paho-mqtt that both clients share: connect with a username and
password, optionally over TLS, and loop in the background.

The vulnerable stack leaves `tls` off, so the CONNECT packet — username and password
included — crosses the wire in clear text, which is exactly what the attacker reads. The
safe stack turns `tls` on, and the same packet becomes an encrypted blob.
"""
from __future__ import annotations

import logging

import paho.mqtt.client as mqtt

from .config import MqttConfig

_logger = logging.getLogger("mqtt")


def connect(config: MqttConfig) -> mqtt.Client:
    """Builds a connected client that is already looping in the background.

    Args:
        config: The broker and credential settings.

    Returns:
        The connected paho client.
    """
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=config.client_id)
    if config.username:
        client.username_pw_set(config.username, config.password)
    if config.tls:
        # Verify the broker against the lab CA; refuse an unencrypted or unknown broker.
        client.tls_set(ca_certs=config.ca_cert)
    client.connect(config.host, config.port, keepalive=60)
    client.loop_start()
    _logger.info("connected host=%s port=%s tls=%s user=%s", config.host, config.port, config.tls, config.username)
    return client
