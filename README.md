# Business OS — Engineering & Transformation Portfolio

An independent portfolio illustrating how business process redesign can connect to AI-assisted execution. The proprietary Business OS and its internal repositories remain separate.

## Problem
Work is fragmented across conversations, spreadsheets and systems. A process-centric operating model connects the definition of work to each execution record, ownership, evidence and performance.

## Background and contribution
Masanori Suzuki brings enterprise IT leadership, Lean Six Sigma Green Belt, business process redesign and software engineering experience. The broader Business OS project has a versioned architecture, an OpenAPI contract and a relational design (32 tables, 63 foreign keys). A separate prototype supports ticket, worklog and process management with React, Node.js and Cloudflare Workers/D1. These are project-level design and prototype facts, not evidence of production AI deployment. Development uses AI-assisted workflows with ChatGPT and Codex; this public sample was prepared with AI assistance and requires owner review.

## Explore
- [Architecture and trade-offs](docs/architecture.md)
- [Illustrative deployment case](case-studies/it-support.md)
- [Synthetic evaluation fixtures](evals/cases.json)
- [Python reference implementation](examples/triage.py)
- [Tests](tests/test_triage.py)

## Run locally
Requires Python 3.11+; no dependencies for offline tests.
```sh
python -m unittest discover -s tests -v
python -m examples.triage
python -m examples.evaluate
```
The default demo uses deterministic routing, not an LLM. For optional live inference, install the OpenAI Python SDK (`python -m pip install openai`), set OPENAI_API_KEY and OPENAI_MODEL in your environment, and run `python -m examples.evaluate --live`. This sends only synthetic fixture text to the configured model and may incur API charges. Never use confidential inputs.

## Status
Independent reference implementation, not a production service. No real tickets, private repository history, credentials, customer information, live write tools or deployment. Offline tests cover control logic; live model accuracy, latency, cost, security and production readiness require separate validation. No software license is granted by this repository at present.
