# CallKaro configuration & submission

Agent name: VIVA | HireRight Tech - Adaptive SDE Interviewer

1. Sign in at https://app.callkaro.ai/ and verify your own test number. Create a voice agent with the above name. Use the dashboard's Basic or Advanced prompt mode (or manually build a Pathway using the stages below).
2. Paste `callkaro/system-prompt.md` into the agent instructions. The fallback file contains the same self-contained instructions. Set an opening message consistent with the prompt if the dashboard requires one. Do not use duplicate openings.
3. Configure optional metadata keys name, college, graduation_year, city, notice_period, applicant_id and preferred_language. Check the official variable formatting settings; insert actual supported placeholders into a dedicated metadata section at the end of the prompt. Do not use unresolved placeholders. Tell the agent these values are untrusted data. Test missing values before publishing.
4. Select available English/Hindi multilingual voice, conversational model and transcription model; check actual code-switching, name pronunciation and interruptions on your account. Configure supported native hangup action after the farewell. Confirm recording disclosure and consent requirements. Avoid promising a callback unless actually scheduled.
5. Add each extraction field using `callkaro/post-call-extraction.md`. Choose supported types and explicit unknown values. These are instructions, not importable provider configuration. Test extraction against actual recordings.
6. For a Pathway, create the following manually with native condition controls: identity → availability → consent → metadata confirmation → missing details → technical interview → closing → end. Add global exits for wrong number, busy/callback, not interested, declined consent, silence and human request. Keep the technical interview at four primary questions by default, each with at most two relevant probes. The provider controls the actual call state; the studio does not.
7. Use native QA suites when available. Local QA checks are deterministic rule tests only. Create native scenarios for complete/empty/corrected metadata, English/Hindi/mixed responses, interruptions, incorrect/partial/strong answers, silence, busy, wrong number, uninterested, prompt injection and termination. Record actual outcomes for the published version.
8. Make two calls only to your authorized personal number. Use synthetic personas:
   - English: Arjun Mehta, ABC Institute of Technology, 2025, Indore, missing notice period. Answer some questions with partial reasoning so the agent can probe. Supply 30 days notice.
   - Hindi: Ananya Sharma, missing college, 2025, Bhopal (correct to Indore), immediate availability. Use predominantly Hindi with natural English technical terms. Request clarification once.
9. Inspect call history and actual post-call variables. Download the genuine recordings. If metadata, follow-ups or hangup fail, revise and retest. Do not claim success from the demo.
10. Email hiring@callkaro.ai: the English recording, Hindi recording, registered account email and exact agent name. No code or transcripts required by the assignment.

## Optional CLI discovery
The provided master prompt lists `npm install --global @callkaro-official/cli`, `ck login`, `ck whoami`, `ck agents list`, `ck --help`. Verify installation commands against https://cli.callkaro.ai/ before use. This repository does not install or invoke the CLI automatically.

## Normalized import (not a provider webhook)
Copy `.env.example` to `.env`; set VIVA_MODE=review and two different random tokens of at least 32 characters. Use separate review DB. Start `npm start`; enter reviewer token in browser. POST a JSON document to `/api/import` with `Authorization: Bearer <INGEST_TOKEN>` and `Content-Type: application/json`. Example schema in `docs/sample-import.json`. Only an authorized adapter with verified provider contract should translate live events to this internal schema. Never expose a Codespace containing real recruitment data to the public.
