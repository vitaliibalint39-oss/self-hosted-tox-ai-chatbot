# SPDX-License-Identifier: GPL-3.0-only
import os
import json
import urllib.request
import urllib.error

URL = os.environ.get("N8N_WEBHOOK_URL", "http://n8n:5678/webhook/tox-ai")

def ask_ai(message):
    if not isinstance(message, str):
        return "Invalid message."
    message = message.strip()
    if not message or len(message) > 1000:
        return "Message must contain 1-1000 characters."
    try:
        request = urllib.request.Request(
            URL,
            data=json.dumps({"message": message}).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "X-Chatbot-Token": os.environ["N8N_WEBHOOK_TOKEN"]
            },
            method="POST"
        )
        with urllib.request.urlopen(request, timeout=130) as response:
            data = json.loads(response.read(65536))
            reply = data.get("reply")
            if isinstance(reply, str) and reply.strip():
                return reply.strip()
            return "AI returned an empty response."
    except (urllib.error.URLError, TimeoutError):
        return "AI temporarily unavailable."
    except (ValueError, KeyError, TypeError):
        return "AI response error."

if __name__ == "__main__":
    print(ask_ai("Привіт! Представся одним реченням."))
