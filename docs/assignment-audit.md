# Assignment audit — original PDF vs VIVA 2.0

Source: CallKaro AI - Round 2 problem statement, two pages. Page 1 defines call behavior; page 2 defines how to build, evaluation and submission. The master prompt adds optional product/engineering requirements; it does not change the submission.

| PDF requirement | Repository coverage | Verification status |
|---|---|---|
| AI interviewer, HireRight Tech, SDE first round | `callkaro/system-prompt.md` identity and opening | Prompt included; real call pending |
| Reconfirm metadata | Identity check then known fields; `verifyMetadata` | Local metadata tests passed; provider interpolation pending |
| Ask missing college/year/city/notice period | Explicit prompt and extraction instructions | Native test pending |
| Three to five technical primary questions | Four anchors, optional fifth, bounded probes; completed count validation | Local regression passed; native behavior pending |
| Follow-ups react to answers | Per-question probe guidance and conditional policy | Local branch simulation only; semantic adaptation must be tested live |
| Hindi and English | Explicit language continuity; 20 bilingual questions; two synthetic complete reports | Real voice and STT switching pending |
| Never speak empty details | Null/placeholder handling and explicit agent rule | Local rule test passed; live test pending |
| Never promise job/result | Conditional closing and no decision rule | Prompt included; native QA pending |
| Busy/wrong number/not interested | Bounded exit instructions and rehearsal paths | Local test passed; real exit pending |
| Clean closing | Native termination configuration instructions | Verify actual farewell/hangup |
| HR-ready post-call variables | 19 extraction instructions, evidence ledger, missing-data flags | Native extraction pending |
| Build on CallKaro dashboard | Dashboard setup, prompt and fallback | User account/publishing required |
| Own phone tests, fictional details | Two fictional personas in implementation guide | Not yet placed |
| English and Hindi recording | Submission checklist | Pending two genuine recordings |
| Account email and exact agent name | Checklist and setup | User supplies |

## Audit against the extended master prompt
Implemented: zero-dependency demo/review service, question-scoped evidence matching, native prompt and fallback, bilingual question bank, deterministic regression, branch rehearsal, human notes, report deletion/retention, normalized queue/idempotency/dead/conflict states, configuration links, Codespaces, CI, Dockerfile, benchmark and guides. The design palette follows the PDF's burgundy, rose and cream presentation.

Not fully implemented/verified: actual CallKaro deployment, provider-specific webhook/outbound call adapter, provider Pathway import format, real native QA runs, recording handling, automatic callback scheduling, semantic evaluation of candidate concepts, multi-tenant authorization, server-side pagination beyond 500 latest records, applicant deletion/retention, full browser test execution, actual Docker/Codespaces deployment, production load/security benchmarks. Changed technology choice: plain JS + native Node HTTP/SQLite rather than React/TS/Fastify. No third-party packages are needed for the runtime. These are intentional limits or outstanding work, not passed features.

## Final required email
Only send the two genuine recordings (Hindi, English), registered CallKaro account email and exact deployed agent name to hiring@callkaro.ai. No transcripts, prompts or extra documentation are required by the PDF. The studio is an optional demonstration, not a replacement for the native voice agent.
