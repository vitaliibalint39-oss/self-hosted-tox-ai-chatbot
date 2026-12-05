# Dependency and licensing review

Preliminary upstream license inventory:

- [c-toxcore](https://github.com/TokTok/c-toxcore): GPL-3.0-or-later; the Python prototype directly loads the native library through ctypes.
- [Ollama](https://github.com/ollama/ollama/blob/main/LICENSE): MIT.
- [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B): Apache-2.0.
- [n8n](https://n8n.io/legal/): Sustainable Use License and separate enterprise terms; review intended commercial use.

GPL-3.0 is a candidate for the original bridge code, subject to owner approval and provenance review. No license is granted by this inventory. Exact installed package licenses, transitive dependencies and immutable container versions have not been audited. Third-party software and model weights are not included here.
