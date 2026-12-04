FROM python:3.12-slim

LABEL org.opencontainers.image.title="Skills for All AI"
LABEL org.opencontainers.image.description="Offline SFAA catalog and command-line interface"
LABEL org.opencontainers.image.source="https://github.com/ammar49-cyber/Skills-for-all-AI"
LABEL org.opencontainers.image.licenses="Apache-2.0 AND CC-BY-4.0"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /opt/sfaa

COPY pyproject.toml setup.py MANIFEST.in README.md LICENSE LICENSE-CONTENT ./
COPY sfaa/ ./sfaa/
COPY skills/ ./skills/
COPY agents/ ./agents/
COPY catalog/ ./catalog/
COPY schemas/ ./schemas/
COPY evaluations/ ./evaluations/

RUN python -m pip install --no-cache-dir . \
    && useradd --create-home --uid 10001 sfaa \
    && install -d -o sfaa -g sfaa /workspace

USER sfaa
WORKDIR /workspace
ENTRYPOINT ["sfaa"]
