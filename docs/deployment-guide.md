# Deployment guide

## GitHub Codespaces (demo / development)
1. Extract the release ZIP and upload the contents of the repository folder, including `.devcontainer` and `.github`, to GitHub.
2. Select **Code → Codespaces → Create codespace on main**. Choose a 2-core / 4-GB machine if offered. The devcontainer uses Node 22 and runs `npm ci && npm test` on creation.
3. In the terminal run `npm run check`, then `npm run dev`. Open port 3000 (private). No provider credentials are required.
4. Run `npm run benchmark` for the local SQLite benchmark; run browser tests separately as described below.
5. Codespaces can suspend or be deleted. Do not depend on it to receive real production events or store real recruitment data.

## Docker / persistent private review service
This is a deployable single-instance review service, not a verified CallKaro integration or multi-tenant enterprise deployment. A Dockerfile is included; the Docker build itself was not run in the authoring environment. Use a persistent encrypted volume and a TLS/authentication gateway. Set up approved data retention and operational ownership first.

```bash
docker build -t viva:2.0 .
docker volume create viva-data
# Start a synthetic-only demonstration bound to loopback:
docker run --rm -p 127.0.0.1:3000:3000 -v viva-data:/app/data viva:2.0
```

For review mode use separate storage from demo and provision a private env file (chmod 600). Example variables: `VIVA_MODE=review`, `PORT=3000`, `DB_PATH=/app/data/review-v2.sqlite`, two independently generated `REVIEW_TOKEN` and `INGEST_TOKEN` values of at least 32 characters, and an approved `RETENTION_DAYS` value. Do not use the sample tokens in tests. Do not commit the env file. Example invocation:

```bash
docker volume create viva-review-data
docker run -d --name viva-review --restart unless-stopped \
  --env-file /secure/viva.env \
  -p 127.0.0.1:3000:3000 \
  -v viva-review-data:/app/data viva:2.0
```

Use a private TLS reverse proxy with authentication, request limits and secure network restrictions. Never publish an unauthenticated demo containing real data. Do not expose `/api/webhooks/callkaro` until a real provider adapter and authentication are verified. Use the normalized endpoint only from the trusted gateway. There is no automatic test-call button; initiate authorized self-tests in the actual CallKaro dashboard.

## Monitoring and rollback
Probe `/health` and `/ready` (process-level checks). Monitor worker error messages, dead/conflict inbox states, database capacity and HTTP error rates. Logs intentionally avoid request payloads. Review mode requires separate reviewer and ingestion credentials. Stop the service before copying the database and associated WAL files, or use the SQLite backup API. Encrypt backups and test restoration. To roll back, stop the app, restore the prior compatible database snapshot and start the previously validated image. Do not reuse the v1 demo database for v2 because question-scoped evidence semantics changed.

## Browser smoke tests
The authoring environment's managed Chromium policy blocked navigation to localhost. The script below is included, not reported as passing. In Codespaces install Python Playwright in a separate virtual environment if desired:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install playwright
python -m playwright install --with-deps chromium
python tests/browser_smoke.py
```

Keep `npm run dev` running in another terminal. The test uses synthetic data and checks navigation, evidence links, rehearsal, readiness persistence and responsive overflow. It does not call CallKaro. Override `VIVA_TEST_URL` for a different private demo port.

## Production release gates
- Verified CallKaro account, metadata interpolation, supported voice/STT/model and native hangup.
- Real English and Hindi test calls plus exceptional-exit tests, native extraction accuracy and authorized recording/consent.
- Actual event payload/authentication/retry contract verified; mapper and end-to-end ingestion tested with redacted fixtures.
- Browser accessibility and mobile review, real Codespaces and Docker smoke test, disk/network load test.
- Organization-scoped identity and audit, retention/deletion for applicant records and backups, privacy/legal approvals, security review, TLS, monitoring and tested restoration.

Do not claim production release until these checks are completed. For enterprise scale, replace single-instance SQLite and token auth with PostgreSQL, identity provider, scoped roles and robust distributed operational controls.
