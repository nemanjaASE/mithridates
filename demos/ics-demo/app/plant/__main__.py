"""The plant process: the digital twin wired to the broker.

It logs in to the broker with the `simulator` credentials, subscribes to the whole command
subtree, applies every command it receives — it trusts the broker to have let only the
right clients in — and republishes its state, retained, so a late subscriber sees the whole
tree at once. It is a separate container, reachable only on the internal network, exactly as
a real plant sits behind its control room.

Run as `python -m app.plant`.
"""
from __future__ import annotations

import logging
import os
import threading
import time

import paho.mqtt.client as mqtt

from .. import commands
from ..config import MqttConfig
from ..mqtt_link import connect
from .twin import DigitalTwin

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s plant %(message)s")
_logger = logging.getLogger("plant")


class Plant:
    """Ties the digital twin to the broker."""

    def __init__(self, interval: float) -> None:
        self._interval = interval
        self._twin = DigitalTwin()
        self._lock = threading.Lock()
        self._client = connect(MqttConfig.from_env(client_id="water_filtration_simulator"))
        self._client.on_message = self._on_message
        self._client.subscribe(f"{commands.COMMAND_PREFIX}/#", qos=1)

    def run(self) -> None:
        """Publishes state, then steps and republishes forever."""
        self._publish()
        while True:
            time.sleep(self._interval)
            with self._lock:
                self._twin.step(self._interval)
            self._publish()

    def _on_message(self, _client: mqtt.Client, _ud: object, msg: mqtt.MQTTMessage) -> None:
        payload = msg.payload.decode("utf-8", errors="replace").strip()
        change = commands.read_command(msg.topic, payload)
        if change is None:
            _logger.warning("ignored topic=%s payload=%s", msg.topic, payload)
            return
        actuator, state = change
        _logger.info("COMMAND RECEIVED %s -> %s  (from %s)", actuator, state, msg.topic)
        with self._lock:
            self._twin.apply(actuator, state)
        self._publish()

    def _publish(self) -> None:
        with self._lock:
            values = self._twin.topics()
        for subtopic, value in values.items():
            self._client.publish(f"{commands.BASE_TOPIC}/{subtopic}", value, qos=0, retain=True)


def main() -> None:
    """Reads the publish interval and runs the plant."""
    Plant(interval=float(os.environ.get("PUBLISH_INTERVAL", "2.0"))).run()


if __name__ == "__main__":
    main()
