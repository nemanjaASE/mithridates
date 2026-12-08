"""The service the attack targets: a TCP server on port 9000 that runs one-line commands.

    python -m app.target

TODO(attack): replace this placeholder with the service your attack is about. As it is,
the vulnerable stack runs every command it receives and the __safe__ stack refuses them,
so verify.sh passes before a line of the attack is written.
"""
from __future__ import annotations

import asyncio
import logging
import os

PORT = 9000
MAX_LINE = 200
log = logging.getLogger("__TOPIC__-target")


def decide(command: str, variant: str) -> bool:
    """Whether the command runs: the one place where the two stacks differ."""
    return variant == "vulnerable"


async def serve(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    line = (await reader.readline()).decode(errors="replace").strip()[:MAX_LINE]
    if line:
        accepted = decide(line, os.environ["VARIANT"])
        # %r escapes control characters, so a command cannot forge a log line.
        log.info("%s %r", "ACCEPTED" if accepted else "REFUSED", line)
        writer.write(b"accepted\n" if accepted else b"refused\n")
        await writer.drain()
    writer.close()
    await writer.wait_closed()


async def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
    variant = os.environ["VARIANT"]  # required: compose sets it, there is no default
    server = await asyncio.start_server(serve, "0.0.0.0", PORT)
    log.info("listening on port %d, variant %s", PORT, variant)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
