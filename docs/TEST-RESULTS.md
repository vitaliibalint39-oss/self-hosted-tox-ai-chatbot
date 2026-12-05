# Offline verification

Seven unittest checks were rerun successfully on the sanitized local source derivative: Python syntax, invalid input rejection, mocked AI reply, mocked timeout, workflow structure, empty bootstrap template and presence of a network-start guard. Runtime: 0.012 seconds.

The guard check is static, not proof of network isolation. No Tox network connection, Docker image build or native ABI integration was tested. Source publication remains pending.

## Published repository CI

The first GitHub Actions run completed successfully: [run #1](https://github.com/vitaliibalint39-oss/self-hosted-tox-ai-chatbot/actions/runs/47475637254). This confirms the published offline test suite passed at that commit; no live network or Docker build was tested.
