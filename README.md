# Self-hosted Tox AI chatbot

Experimental proof of concept integrating Tox, Python, n8n, Ollama and Qwen on a CPU-only Linux VPS.

## Architecture

Tox → Python bridge → n8n (message validation → local Qwen → reply) → Python bridge → Tox.

The original lab used CentOS Stream 9, Docker, PostgreSQL 17, four virtual CPUs and 16 GB RAM. The local model was Qwen 3.5 4B.

## Results

The original prototype exchanged messages in English and Ukrainian. Two observed response intervals were 36 and 3 seconds; these are not throughput benchmarks. The Tox component was discontinued following a hosting-provider network warning. The automation and database containers remained running.

Read the [engineering case study](docs/CASE-STUDY.md).

## Status

Experimental, not production-ready. Source release is pending final rights and dependency-license review. No live network deployment is recommended without explicit provider authorization. This repository currently documents the experiment; it does not yet contain a runnable release.
