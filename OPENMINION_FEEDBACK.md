# Developer Feedback on OpenMinion 0.1 (`openminion/openminion`) & Cortensor Integration

Tested against `openminion/openminion` (`0.1.x` alpha, inspected Dec 6, 2026):

1. **Python `3.10` Runtime Compatibility Friction:** Many developer machines and enterprise sandboxes standardize on Python 3.10 LTS, while OpenMinion 0.1 targets `3.11+`. Keeping core session/trace verification free of 3.11-only syntax (`Self`, `tomllib`) widens immediate local adoption.
2. **Standardized JSON Run-Trace Export Schema:** OpenMinion exposes sessions, threads, runs, and artifacts, which are great primitives. Shipping an explicit `openminion run export --format trace-v1.json` command with deterministic `tool_calls[]`, `tokens_used`, and `artifacts[]` fields makes third-party safety auditors (`MinionAudit`), CI gates, and eval harnesses work out of the box without scraping daemon internals.
3. **First-Class Cortensor Router PoI Hook (`pre_tool_verify`):** When an OpenMinion agent routes reasoning through decentralized Cortensor miners (`OpenAI SDK` compatible base URL), adding a lightweight PoI confidence threshold before executing high-privilege local tools (`shell.exec`, `workspace.write`) prevents single-miner hallucinations or prompt-injected miner outputs from mutating host files.
4. **Built-in Loop & Token Circuit Breakers:** Defaulting tool-call repetition detection (`>= 3` identical signatures) and strict per-run token/USD ceilings at the runtime boundary directly turns OpenMinion's "proof-gated bounded autonomy" design into a hard runtime guarantee.
