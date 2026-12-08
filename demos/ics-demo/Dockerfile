# The image for the two Python services: the plant (digital twin) and the SCADA console.
FROM python:3.14-slim

LABEL org.opencontainers.image.title="Mithridates: ics-demo (plant + console)" \
      org.opencontainers.image.description="IBIS-style MQTT water plant for the sniffing demo. Run locally only." \
      org.opencontainers.image.licenses="MIT"

COPY --from=ghcr.io/astral-sh/uv:0.12.7 /uv /uvx /bin/

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH"

WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project
COPY app ./app

# Neither service runs as root.
RUN useradd --system --uid 10001 --no-create-home appuser
USER appuser

# The command (python -m app.plant or python -m app.scada) is set per service in compose.
CMD ["python", "-m", "app.plant"]
