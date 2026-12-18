# VIVA 2.0 — Architecture

## Design principle
The assessed product is the CallKaro telephone interviewer, not the supporting dashboard. The agent must work when the dashboard is offline. VIVA keeps all speech processing and conversation inference on CallKaro, then accepts normalized post-call evidence for human review. The local rehearsal engine is a deterministic specification aid, not a connected model.

```mermaid
flowchart LR
    C[Applicant] <-->|Telephone| K[CallKaro native agent]
    K --> X[Native post-call variables + transcript]
    X -. verified provider mapping required .-> G[Authorized mapper / gateway]
    G --> I[Normalized event endpoint]
    I --> Q[(SQLite inbox)]
    Q --> W[Single bounded worker]
    W --> R[(Reports + notes + audit)]
    R --> A[Authenticated review API]
    A --> U[HR Review Studio]
    B[Versioned bilingual question bank] --> P[Dashboard-ready prompt]
    P -. manual deployment .-> K
    B --> S[Local rehearsal / regression]
```

Dashed connections require manual configuration or a verified provider adapter; they are not currently automatic. No voice network calls run through the Node process.

## Components
| File | Responsibility |
|---|---|
| `callkaro/system-prompt.md` | Self-contained native agent behavior and five anchor questions |
| `callkaro/fallback-prompt.md` | Same behavior for prompt-based mode |
| `callkaro/question-bank.json` | 20 bilingual questions with stable IDs and probes |
| `callkaro/extraction.json` | Native extraction field instructions, not provider import schema |
| `src/core.js` | Metadata normalization, bounded response policy, validated canonical reports and question-scoped quote matching |
| `src/store.js` | SQLite WAL, migrations via additive DDL, atomic report writes, event deduplication, durable inbox, conflict state, notes and retention |
| `src/server.js` | HTTP API, static asset delivery, authentication, request size and rate limits, worker lifecycle |
| `public/rehearsal.js` | Scripted state machine for branch exploration |
| `public/app.js` | Responsive studio, evidence navigation, configuration links, QA and manual readiness checklist |
| `src/scenarios.js` | Deterministic local QA checks |
| `tests/` | Rule, storage, HTTP and rehearsal regression |

## Conversation design
Identity → availability → consent → metadata confirmation/collection → 3–5 distinct primary questions (default 4) → conditional closing → native hangup. An explicit exit overrides all normal states. Language changes preserve the question index. Busy callers may request a callback; do not promise it is booked unless a real scheduling action succeeds. Known and corrected metadata is kept apart from technical evidence. See `callkaro/system-prompt.md` for the actual model instructions. Native state transitions and hangup behavior must be tested in CallKaro, not inferred from local simulation.

## Data and reliability
`POST /api/events/normalized` validates a canonical document and stores it in the inbox transaction before returning 202. The worker polls every 500 ms and processes one pending event at a time. Canonical JSON hashing ignores object key order. The report and processed-event hash are written together. An exact duplicate returns the existing call ID. A changed payload for the same call ID is quarantined as `conflict`, never overwrites a reviewed report. Failed events are retried up to three times then marked `dead`. A reviewer can request replay of dead events. Conflicts require manual reconciliation. This is intentionally not automatic late-analysis merging, which would need verified provider event sequencing. `/api/import` is a synchronous normalized import for controlled manual use.

The canonical input schema is represented by `docs/sample-import.json` and the runtime validation in `src/core.js`. Transcript turns require `question_id` for a scoped quote match. Never invent IDs or timestamps; unscoped turns remain unmatched. A unique candidate utterance within the relevant question is required; agent turns and ambiguous repeated quotes are excluded. Punctuation/whitespace normalization is conservative. Matching a quote does not prove that the transcription or technical interpretation is correct. Imported summaries remain human-review material.

## Trade-offs and scaling
Node 22 and native SQLite avoid external package downloads, a separate database, and a frontend build chain. The original preferred React/TypeScript/Fastify stack is intentionally not used. The browser renders native DOM nodes with textContent, not injected HTML. The store uses synchronous operations, so keep payloads bounded and single-instance deployment low-volume. List endpoints return the latest 500 records; the UI paginates the loaded list in pages of ten. For larger use, implement indexed server pagination and migrate the store to PostgreSQL, add tenant-scoped access, distributed rate limits and a durable multi-worker queue. SQLite is experimental in Node 22 and the deployment should pin a tested patch release.

## Trust boundaries
Candidate speech and metadata are untrusted. They cannot change server credentials, policies or reviewer actions. CallKaro must enforce the native prompt and permitted tools. The adapter is deliberately not fabricated. The review app requires separate bearer credentials for reviewer and ingestion; demo is synthetic only. See security and deployment guides for remaining production gates.
