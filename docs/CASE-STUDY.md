# Building a self-hosted AI chatbot with Tox, n8n and Ollama

## From successful messaging to unexpected network challenges

On December 3–4, 2026, I experimented with a locally hosted AI assistant on a budget CPU-only Linux VPS. The goal was to connect decentralized messaging with workflow automation and local language-model inference without a paid external AI API.

## Infrastructure and architecture

The lab used four virtual CPUs, 16 GB RAM, CentOS Stream 9, Docker, n8n, PostgreSQL and Ollama. A Python bridge used libtoxcore through ctypes. Incoming messages were restricted to an authorized contact, validated, queued and submitted to an authenticated webhook. The four-node workflow accepted a message, validated it, requested a response from Qwen and returned the result. The original code limited accepted requests to three per minute, used bounded queues and disabled saved n8n execution data. These controls are not a comprehensive security audit.

## Functional results

The chatbot exchanged messages in English and Ukrainian during the original experiment. The visible message timestamps show two observed response intervals of 36 and 3 seconds. These are individual end-to-end observations, not a throughput benchmark. A rate-limit message appeared alongside a subsequent reply; correct rate-limit behavior remains unverified.

The workflow configured Qwen 3.5 4B with a 4096-token context, two CPU threads, a maximum generation of 256 tokens, temperature 0.3 and thinking disabled. The model remained installed after the experiment.

## Network incident and response

A hosting provider subsequently warned about P2P and scan-like network activity. This classification describes observed traffic, not proof of intentional port scanning. The available evidence does not conclusively attribute every observed flow to Tox. I investigated the network activity and discontinued the Tox component. The remaining automation and database containers continued running.

## Lessons learned

Functional application tests are insufficient for production readiness: network behavior, provider acceptable-use policies, observability and controlled service shutdown matter just as much. A messaging transport should be replaceable without disrupting the AI and automation layers.

Future work includes an isolated lab evaluation, infrastructure monitoring, alert-state persistence, deduplication and recovery notifications. Those capabilities are proposed, not delivered by the chatbot.

The original prototype was functionally tested. The sanitized source derivative has not been live-tested, and its native integration and Docker build remain unverified. This public case study does not include private support correspondence or original network identifiers.
