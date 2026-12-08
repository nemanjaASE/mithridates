"""A small stand-in for the IBIS SCADA console: a legitimate operator client.

It exists so there is honest traffic on the wire for the attacker to read. It logs in to
the broker with the `scada` credentials, runs a short, harmless routine, disconnects, and
repeats. Because it reconnects each cycle, a fresh CONNECT packet — carrying the username
and password — crosses the broker every few seconds; on the plaintext broker that is what
the attacker captures. A persistently connected client would send its password only once, at
startup, which is easy to miss. An intermittent field console is both realistic and the
thing that makes the capture dependable.

Run as `python -m app.scada`.
"""
from __future__ import annotations

import logging
import time

from .. import commands
from ..config import MqttConfig
from ..mqtt_link import connect

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s scada %(message)s")
_logger = logging.getLogger("scada")

# A dull, legitimate routine: the console re-asserts the safe resting state each visit.
_ROUTINE = (("inlet-valve", "close"), ("pump-1", "start"), ("pump-2", "start"))
_PERIOD = 8.0


def main() -> None:
    """Connects as the operator, issues the routine, disconnects, and repeats forever."""
    config = MqttConfig.from_env(client_id="scada_console")
    while True:
        client = connect(config)
        for actuator, action in _ROUTINE:
            command = commands.build(actuator, action)
            client.publish(command.topic, command.payload, qos=1)
            _logger.info("routine %s -> %s", actuator, action)
            time.sleep(0.5)
        client.loop_stop()
        client.disconnect()
        time.sleep(_PERIOD)


if __name__ == "__main__":
    main()
