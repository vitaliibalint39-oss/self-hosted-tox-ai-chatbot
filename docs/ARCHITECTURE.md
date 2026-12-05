# Architecture

```mermaid
flowchart LR
  A[Tox client] <--> B[Python bridge]
  B <--> C[Authenticated n8n webhook]
  C --> D[Message validation]
  D --> E[Ollama / Qwen]
  E --> F[Reply formatting]
  F --> B
```

PostgreSQL supports the n8n infrastructure; the chatbot does not implement persistent conversation memory. No monitoring or incident-management integration is included.
