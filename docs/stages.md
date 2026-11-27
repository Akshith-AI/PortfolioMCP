# Staged implementation

Continue from the initial reusable implementation in commit 6953c64. Each stage
has a concrete acceptance check and a separate commit when repository files change.

| Stage | Work | Acceptance | Status |
| --- | --- | --- | --- |
| 1. Build and container verification | Build image, validate non-root runtime, exercise all eight tools, custom read-only data, HTTP protections; add CI runtime check | Local tests pass; real container responses match configured JSON | Complete locally; GitHub Actions awaits a push |
| 2. Personal data | Prepare a separate personal JSON using approved public sources | No fictional records, guessed claims, or private information; schema passes; owner reviews data | Awaiting approved sources |
| 3. Public deployment | Choose hosting, configure data, HTTPS, host/origin allowlists and limits | Deployed endpoint passes scripts/verify_endpoint.py against reviewed data | Awaiting hosting access and any necessary cost/publication approval |
| 4. Website integration | Inspect existing website, adapt Connect with AI section and copy button | Existing checks, mobile/keyboard/copy behavior pass; real endpoint displayed | Awaiting website repository; production publication requires approval |
| 5. Acceptance and release | Inspector, selected AI client, recruiter and application workflows, CI | Verify all applicable original definition-of-done requirements | Pending stages 2–4 |

## Stage 1 evidence

- Docker image built successfully using Python 3.12.
- Runtime user is UID 10001, not root.
- All eight MCP tool responses and technology filtering verified over container HTTP.
- A separate container served custom fictional JSON from a read-only bind mount.
- Writes to the mounted file were rejected; host/origin/body protections were verified.
- All 25 existing automated tests passed.
- Temporary test containers were removed after verification.
- Added a reusable endpoint verification script and CI container startup/verification/cleanup.

No production service or personal information was published. Existing external
acceptance requirements remain pending; this stage does not imply full release.
