#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
capability-broker MCP server (stdio, zero-dependency, read-only).

Implements the subset needed by MCP clients:
  initialize / notifications/initialized / tools/list / tools/call / ping

Transport: newline-delimited JSON-RPC 2.0 on stdin/stdout.
stdout carries protocol messages only; all diagnostics go to stderr.
No network, no writes, no file mutations.
"""
import json
import os
import sys

# Windows pipes default to the ANSI code page (cp936 here). MCP clients speak UTF-8.
for stream in (sys.stdin, sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capability_broker as cb

PROTOCOL_VERSIONS = ["2025-06-18", "2025-03-26", "2024-11-05"]
SERVER_INFO = {"name": "capability-broker", "version": "2.0.0"}

TOOLS = [
    {
        "name": "search_capability",
        "description": "按任务/关键词查本地已装 skill，返回排序结果、圈归属与命中原因。只读。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "minLength": 1, "maxLength": 512},
                "ring": {"type": "string", "pattern": "^R([0-9]|1[0-9])$"},
                "limit": {"type": "integer", "minimum": 1, "maximum": 20, "default": 5},
                "include_archived": {"type": "boolean", "default": False},
            },
            "required": ["query"],
        },
    },
    {
        "name": "check_overlap",
        "description": "装前查重：目标可以是已装 skill id、GitHub 仓库 owner/repo、或一段任务描述。返回 DUPLICATE/OVERLAP/NEW/BROKEN/UNKNOWN。只读。",
        "inputSchema": {
            "type": "object",
            "properties": {"target": {"type": "string", "minLength": 1, "maxLength": 2048}},
            "required": ["target"],
        },
    },
    {
        "name": "plan_task",
        "description": "把一个目标拆成「圈 → skill → 步骤」，附交接字段；命中圈有配额，截断会显式报告。只读。",
        "inputSchema": {
            "type": "object",
            "properties": {"goal": {"type": "string", "minLength": 1, "maxLength": 2048}},
            "required": ["goal"],
        },
    },
    {
        "name": "load_skill",
        "description": "启用一个已归档 skill：移回 .agents/skills 并在 .claude/.codex 建 junction。会改文件系统。",
        "inputSchema": {
            "type": "object",
            "properties": {"skill_id": {"type": "string", "minLength": 1, "maxLength": 128}},
            "required": ["skill_id"],
        },
    },
    {
        "name": "registry_status",
        "description": "返回注册表状态：已装数、坏件、漂移、候选数、圈覆盖。只读。",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def log(msg):
    sys.stderr.write("[capability-broker] %s\n" % msg)
    sys.stderr.flush()


def send(obj):
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def result(id_, payload):
    send({"jsonrpc": "2.0", "id": id_, "result": payload})


def error(id_, code, message):
    send({"jsonrpc": "2.0", "id": id_, "error": {"code": code, "message": message}})


def call_tool(name, args):
    skills, cands, rings = cb.load()
    if name == "search_capability":
        q = args.get("query", "")
        ring = args.get("ring")
        try:
            limit = int(args.get("limit", 5))
        except Exception:
            return {"ok": False, "code": "BAD_LIMIT", "detail": "limit 必须是整数"}
        return cb.search(q, ring, limit, skills, rings, bool(args.get("include_archived")))
    if name == "load_skill":
        return cb.load_skill(args.get("skill_id", ""))
    if name == "check_overlap":
        return cb.overlap(args.get("target", ""), skills, cands)
    if name == "plan_task":
        return cb.plan(args.get("goal", ""), skills, rings)
    if name == "registry_status":
        return cb.status(skills, cands, rings)
    return {"ok": False, "code": "UNKNOWN_TOOL", "detail": name}


def handle(msg):
    method = msg.get("method")
    id_ = msg.get("id")
    params = msg.get("params") or {}
    if method == "initialize":
        requested = params.get("protocolVersion")
        version = requested if requested in PROTOCOL_VERSIONS else PROTOCOL_VERSIONS[0]
        result(id_, {
            "protocolVersion": version,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": SERVER_INFO,
            "instructions": "只读能力目录：search_capability / check_overlap / plan_task / registry_status。",
        })
        return
    if method == "notifications/initialized":
        return
    if method == "ping":
        result(id_, {})
        return
    if method == "tools/list":
        result(id_, {"tools": TOOLS})
        return
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        if not isinstance(args, dict):
            error(id_, -32602, "arguments must be an object")
            return
        try:
            out = call_tool(name, args)
        except Exception as exc:  # never leak traceback to stdout
            log("tool error: %r" % exc)
            result(id_, {"content": [{"type": "text", "text": json.dumps(
                {"ok": False, "code": "INTERNAL", "detail": str(exc)}, ensure_ascii=False)}],
                "isError": True})
            return
        result(id_, {
            "content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False, indent=2)}],
            "structuredContent": out,
            "isError": False,
        })
        return
    if id_ is not None:
        error(id_, -32601, "method not found: %s" % method)


def main():
    log("stdio ready; pid=%d" % os.getpid())
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except Exception:
            error(None, -32700, "parse error")
            continue
        if not isinstance(msg, dict):
            error(None, -32600, "invalid request")
            continue
        handle(msg)


if __name__ == "__main__":
    main()


