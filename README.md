# MinionAudit — OpenMinion 0.1 Execution Trace Guardrail & Cortensor PoI Consensus Verifier

**Built for Cortensor Hackathon #5 on DoraHacks (`$1,150 USD`)**

`MinionAudit` is a zero-dependency companion security & verification workbench for **OpenMinion 0.1** (`openminion/openminion`) agents running inference via **Cortensor's Decentralized Router**. It validates multi-miner **Proof-of-Inference (PoI)** consensus, intercepts prompt-injection tool calls (`PATH_TRAVERSAL_BLOCKED`, `DANGEROUS_SHELL_BLOCKED`, `TOOL_LOOP_BREAKER`, `BUDGET_CAP_EXCEEDED`), and exports tamper-evident SHA-256 execution receipts plus an **MCP JSON-RPC 2.0** + **A2A `/.well-known/agent.json`** inspectable interface.

## Core Modules
1. **Cortensor Router PoI Verifier (`src/cortensor_router.py`)**
   - Supports OpenAI-compatible Cortensor Router endpoints (`CORTENSOR_ROUTER_URL`, `CORTENSOR_API_KEY`) plus a deterministic multi-miner PoI simulator computing pairwise token cosine similarity across `N` miners and slashing Byzantine outliers.
2. **OpenMinion 0.1 Trace & Guardrail Auditor (`src/openminion_trace.py`)**
   - Parses OpenMinion 0.1 `session_id`, `run_id`, `tool_calls`, `tokens_used`, `cost_usd`, and `artifacts`, enforcing sandbox path checks, shell allowlists, repeated-loop breakers, and cost limits.
3. **Dual-Mode War Room UI & MCP Server (`web/index.html`, `docs/index.html`, `src/server.py`)**
   - Full REST + `/mcp` + `/.well-known/agent.json` server locally on port `8840`, plus standalone browser mode on GitHub Pages (`https://briantrivo.github.io/minionaudit-cortensor/`).

## Quick Start (Zero External Runtime Dependencies)
Requires Python `3.10+`:
```bash
python -m unittest discover -s tests -v
python scripts/probe_live.py
python -m src.cli audit-trace --preset injection_loop
python -m src.cli verify-poi --miners 6 --byzantine-pct 33
python -m src.cli serve --port 8840
```

## Actionable OpenMinion 0.1 Feedback
See [OPENMINION_FEEDBACK.md](OPENMINION_FEEDBACK.md) for concrete alpha UX, schema, and Cortensor Router integration findings.

## License
MIT License — see [LICENSE](LICENSE).
