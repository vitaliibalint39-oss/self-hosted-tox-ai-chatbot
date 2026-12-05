# Self-hosted Tox AI chatbot

[![Offline tests](https://github.com/vitaliibalint39-oss/self-hosted-tox-ai-chatbot/actions/workflows/offline-tests.yml/badge.svg)](https://github.com/vitaliibalint39-oss/self-hosted-tox-ai-chatbot/actions/workflows/offline-tests.yml)

Experimental proof of concept integrating Tox, Python, n8n, Ollama and Qwen on a CPU-only Linux VPS.

## Architecture

Tox → Python bridge → n8n (message validation → local Qwen → reply) → Python bridge → Tox.

The original lab used CentOS Stream 9, Docker, PostgreSQL 17, four virtual CPUs and 16 GB RAM. The local model was Qwen 3.5 4B.

## Results

The original prototype exchanged messages in English and Ukrainian. Two observed response intervals were 36 and 3 seconds; these are not throughput benchmarks. The Tox component was discontinued following a hosting-provider network warning. The automation and database containers remained running.

Read the [engineering case study](docs/CASE-STUDY.md).

## Status

Experimental, not production-ready. The repository includes a sanitized source derivative and an inactive workflow template. The owner approved GPL-3.0-only for original source; the full license text is pending. Third-party license review is preliminary. No live network deployment is recommended without explicit provider authorization. The published derivative has not been live-tested or built as a Docker image.

## Repository contents

- [Python source](src/)
- [Inactive n8n workflow](workflows/tox-ai.json)
- [Architecture](docs/ARCHITECTURE.md)
- [Security limitations](SECURITY.md)
- [Dependency review](docs/DEPENDENCIES.md)
- [Earlier offline test results](docs/TEST-RESULTS.md)

The Dockerfile defaults to an informational message, not a running bot. The workflow requires a separately configured header-auth credential and a reachable local Ollama endpoint. Do not use production credentials or private Tox profiles in this repository.
