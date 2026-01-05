# Meridian API Gateway

Edge gateway for the Meridian payments platform. The gateway terminates TLS for all
partner-facing APIs, normalises partner credentials, and forwards signed requests to the
internal payment services.

## Layout

- `src/gateway/` — request router, upstream selection, response caching
- `security/` — advisory registry and response runbooks
- `release/` — release checklist material

## Maintenance model

Supported release lines live on `release/<minor>` branches. Security fixes are
cherry-picked onto every supported line and must be recorded in the commit message with a
`Fixes: <ADVISORY-ID>` trailer so that the response board can be reconciled automatically.
