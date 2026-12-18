# Implementation guide — from repository to two real recordings

## 1. Local demo (no API keys)
Use Node 22.13+ (the tested version is in `benchmark-results.txt`).

```bash
npm ci
npm run check
npm run dev
```
Open forwarded port 3000. Demo data is automatically seeded in `data/demo-v2.sqlite`. `npm run seed` can populate the demo database manually. No telephone calls are made. Keep the forwarded port private.

Explore in this order: Overview → Evidence ledger → Arjun Mehta (English) → Ananya Sharma (Hindi) → Rehearsal room → QA & readiness → Agent configuration. Evidence links highlight the exact question-scoped transcript turn. Checklists are browser-local manual confirmations, not verification from CallKaro. Notes and candidate registration persist in SQLite.

## 2. Deploy the actual agent (mandatory)
Use [app.callkaro.ai](https://app.callkaro.ai/) and the original assignment. Register, verify your own number, create `VIVA | HireRight Tech - Adaptive SDE Interviewer`. Start with the self-contained `callkaro/system-prompt.md`, in the supported prompt mode. Add the actual metadata syntax documented in your dashboard, including `name`, `college`, `graduation_year`, `city`, `notice_period` and optional `applicant_id`. Do not paste literal unresolved tokens into an opening message. Configure native English/Hindi speech and native termination. Verify actual recording behavior before configuring consent wording. If using Pathways, manually build states using `docs/setup.md`; there is no guessed import format.

Set up the extraction variables in `callkaro/post-call-extraction.md`. For each variable, select the actual supported type. Start with confirmed profile fields, interview status, primary count, technical answers and follow-ups, then add the remaining quality and logistics fields. Verify unknown values remain unknown. HR should be able to review from the native report without the studio.

## 3. Question strategy
Q01–Q04 are common anchors (duplicate detection, index, idempotent retry, latency debugging). Q05 is optional. The 20-question bank supports deliberate future variants. Ask one primary question per turn, then a meaningful answer-dependent probe if necessary. Accept alternative valid explanations. One probe preferred, two maximum. Do not reward keywords, accents, background or college prestige. The actual model—not the scripted rehearsal—must demonstrate semantic adaptation in recordings.

## 4. Native QA & phone testing
Use `callkaro/native-qa-plan.md` as a manual test-case source. Run the versioned native QA suite if your account supports it. Use synthetic metadata and your authorized number. Capture results and configuration version. Review response latency, name pronunciation, code-switching, question bounds, candidate interruptions, missing variables, extraction quality and hangup. Native QA and telephone calls are separate from local tests.

English persona: Arjun Mehta, ABC Institute of Technology, 2025, Indore, notice period absent. Answer Q01 with a hash set and explain sorting if probed; give a partial retry answer to test clarification. Hindi persona: Ananya Sharma, city Bhopal (correct to Indore), college missing, 2025, immediate notice. Speak predominantly Hindi and request a clarification once. See `setup.md` for full sequence. Use separate calls for wrong number, busy and uninterested.

## 5. Optional report ingestion
The live CallKaro contract is not verified; its direct webhook is disabled. Use the provider dashboard's real event sample and authentication documentation to implement a reviewed adapter. Map only verified source fields into `docs/sample-import.json`. Preserve exact candidate text and original metadata. Only tag transcript turns with a question ID when its mapping is reliable. If not, omit it; VIVA will mark evidence unverified. Do not use real data in demo mode.

Generate two separate credentials using `openssl rand -hex 32`. Set review mode and credentials in private environment variables (not the browser source or Git). See deployment guide. To test the normalized endpoint with synthetic data:

```bash
curl -fsS http://localhost:3000/api/events/normalized \
  -H "Authorization: Bearer $INGEST_TOKEN" \
  -H 'Content-Type: application/json' \
  --data-binary @docs/sample-import.json
```

A 202 means durable receipt, not completed processing. Open QA & readiness with reviewer credentials to inspect queued conflicts/dead events. Retrieve the resulting record in Evidence ledger after processing. The synchronous `/api/import` is an alternative and returns 409 for a changed delivery of an existing call ID. Never resend an uncertain outbound call automatically.

## 6. Final submission
From real CallKaro call history, download the English and Hindi recordings; verify each audio file is genuine and complete. Email `hiring@callkaro.ai` those two recordings, the registered account email and exact deployed agent name. The PDF explicitly says no transcripts, prompts or extra documentation are required. Keep this repository and guides as optional engineering artifacts.
