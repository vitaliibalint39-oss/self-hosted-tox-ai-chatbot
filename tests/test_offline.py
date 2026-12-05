# SPDX-License-Identifier: GPL-3.0-only
import ast
import io
import json
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import ai_client

class OfflineTests(unittest.TestCase):
    def test_python_syntax(self):
        for path in (ROOT / "src").glob("*.py"):
            ast.parse(path.read_text())
    @patch("ai_client.urllib.request.urlopen")
    def test_invalid_input(self, mocked):
        for value in (None, "", "x" * 1001):
            ai_client.ask_ai(value)
        mocked.assert_not_called()
    @patch.dict(os.environ, {"N8N_WEBHOOK_TOKEN": "synthetic-test"})
    @patch("ai_client.urllib.request.urlopen")
    def test_reply(self, mocked):
        mocked.return_value.__enter__.return_value = io.BytesIO(b'{"reply":"hello"}')
        self.assertEqual(ai_client.ask_ai("test"), "hello")
    @patch.dict(os.environ, {"N8N_WEBHOOK_TOKEN": "synthetic-test"})
    @patch("ai_client.urllib.request.urlopen", side_effect=TimeoutError)
    def test_timeout(self, mocked):
        self.assertEqual(ai_client.ask_ai("test"), "AI temporarily unavailable.")
    def test_workflow(self):
        data = json.loads((ROOT / "workflows/tox-ai.json").read_text())
        self.assertFalse(data["active"])
        self.assertEqual(len(data["nodes"]), 4)
    def test_bootstrap_template(self):
        self.assertEqual(json.loads((ROOT / "config/bootstrap.example.json").read_text()), [])
    def test_guard_present(self):
        self.assertIn('ENABLE_TOX_NETWORK', (ROOT / "src/bot.py").read_text())

if __name__ == "__main__":
    unittest.main()
