#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Smoke tests for broker/server.py over real stdio, batch mode (no MCP SDK)."""
import json, os, subprocess, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SERVER = os.path.join(os.path.dirname(HERE), "server.py")


def run_session(messages, timeout=20):
    p = subprocess.Popen(
        [sys.executable, "-B", SERVER],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, encoding="utf-8",
    )
    payload = "\n".join(json.dumps(m, ensure_ascii=False) for m in messages) + "\n"
    out, err = p.communicate(payload, timeout=timeout)
    responses = {}
    for line in out.splitlines():
        line = line.strip()
        if not line:
            continue
        msg = json.loads(line)
        responses[msg.get("id")] = msg
    return responses, err


class StdioTest(unittest.TestCase):
    def test_handshake_tools_and_calls(self):
        msgs = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                        "clientInfo": {"name": "test", "version": "0"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
             "params": {"name": "search_capability", "arguments": {"query": "写论文", "limit": 3}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call",
             "params": {"name": "check_overlap", "arguments": {"target": "openai/skills"}}},
            {"jsonrpc": "2.0", "id": 5, "method": "tools/call",
             "params": {"name": "plan_task", "arguments": {"goal": "写论文并做 PPT"}}},
            {"jsonrpc": "2.0", "id": 6, "method": "tools/call",
             "params": {"name": "registry_status", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 99, "method": "no/such"},
        ]
        r, err = run_session(msgs)
        self.assertEqual(r[1]["result"]["serverInfo"]["name"], "capability-broker")
        self.assertEqual(r[1]["result"]["protocolVersion"], "2025-06-18")
        names = [t["name"] for t in r[2]["result"]["tools"]]
        self.assertEqual(names, ["search_capability", "check_overlap", "plan_task", "registry_status"])

        def payload(i):
            msg = r[i]
            self.assertFalse(msg["result"]["isError"], msg)
            return json.loads(msg["result"]["content"][0]["text"])

        self.assertTrue(payload(3)["results"])
        self.assertEqual(payload(4)["verdict"], "DUPLICATE")
        ids = [s["skill"] for s in payload(5)["steps"]]
        self.assertTrue({"pptx", "officecli-pptx"} & set(ids), ids)
        self.assertGreater(payload(6)["installed"], 180)
        self.assertEqual(r[99]["error"]["code"], -32601)


if __name__ == "__main__":
    unittest.main(verbosity=2)
