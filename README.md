# VIVA — The Interview Studio

**Every answer has context.** A voice-first technical screening project for HireRight Tech, built around the CallKaro AI final-round FDE assignment.

VIVA 2.0 introduces a PDF-inspired burgundy / coral / warm ivory interface, a question-scoped Evidence Ledger, two completed synthetic bilingual interviews, an interactive local Rehearsal Room, a native-agent configuration library, readiness checklist and a durable normalized ingestion inbox. It is a tested local implementation with explicit live-integration and enterprise release gates—not a claim of a deployed production voice agent.

## Quick start in Codespaces

Extract this repository into GitHub (include `.devcontainer` and `.github`). Create a Codespace, then run:

```bash
npm ci
npm run check
npm run dev
```

Open port **3000** privately. Node 22.13+ is required. No external dependencies or credentials are needed for the synthetic demo. The app creates `data/demo-v2.sqlite` automatically. `npm start` runs without watch mode; `npm run seed` seeds the demo; `npm run benchmark` measures local SQLite reads. `npm run build` performs syntax/configuration validation (no bundling is necessary).

## What to explore
- Overview: persisted demo metrics and four-stage call architecture.
- Applicants: searchable synthetic directory and registration.
- Evidence ledger: confirmed/corrected metadata, English/Hindi question-level records, linked transcript turns and human notes.
- Rehearsal room: deterministic branch exploration; not an AI or a telephone simulation.
- QA & readiness: local checks, manual final-round checklist, review-mode inbox status.
- Agent configuration: bilingual prompt, 20-question bank, extraction instructions and guides.

## Start here for the actual final round
1. Read [implementation guide](docs/implementation-guide.md) and [assignment audit](docs/assignment-audit.md).
2. Configure the actual agent in CallKaro using [system prompt](callkaro/system-prompt.md), [extraction instructions](callkaro/post-call-extraction.md) and [setup](docs/setup.md).
3. Place two real authorized self-test calls, English and Hindi, then inspect the recordings and native variables. No real calling occurs in this app.
4. Email hiring@callkaro.ai the two recordings, your registered account email and exact deployed agent name. The PDF says no code, transcripts or extra docs are required.

## Engineering handover
- [Architecture](docs/architecture.md)
- [Implementation guide](docs/implementation-guide.md)
- [Deployment guide](docs/deployment-guide.md)
- [Assignment audit](docs/assignment-audit.md)
- [Security / production gates](docs/security.md)
- [Platform capability verification](docs/platform-capabilities.md)
- [Native QA plan](callkaro/native-qa-plan.md)
- [Test results](docs/test-results.txt) and [benchmark](docs/benchmark-results.txt)

## Important limitations
The direct CallKaro webhook intentionally fails closed: its actual payload and authentication were not accessible. A trusted verified mapper can use the implemented authenticated normalized endpoint. No live calls, account access, model selection, provider-side simulations or real recordings were performed. Browser navigation was blocked by the authoring environment's managed Chromium policy; a smoke-test script is provided for Codespaces. Docker and actual Codespaces deployment have not been tested here. The runtime deliberately uses native Node HTTP/SQLite and plain JS instead of the preferred React/TypeScript/Fastify stack. Review mode is a private single-instance service, not fully enterprise hardened. Never put real applicants into the demo. See the audit for a requirement-by-requirement status.
