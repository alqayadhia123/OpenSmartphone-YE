# OpenSmartphone-YE prototype hardening patch v0.1

This is a new additive patch. It does not replace or overwrite the uploaded `opensmartphone-ye.zip`.

## Findings addressed

1. The uploaded server listened on `0.0.0.0`. Change the default bind to loopback.
2. Add host/origin checks, security headers, a small per-process rate limit, and optional remote bearer-token protection.
3. Stop replacing malformed JSON state with demo/default data.
4. Use atomic JSON writes and preserve one previous valid version.

## Integrate

In `server.ts`, replace the `app.listen(PORT, '0.0.0.0', ...)` binding with:

```ts
const HOST = process.env.HOST ?? '127.0.0.1';
app.listen(PORT, HOST, () => {
  console.log('OpenSmartphone-YE at http://' + HOST + ':' + PORT);
});
```

Mount the middleware before API routes:

```ts
import { createServerHardening } from './patch/server-hardening.mjs';

app.disable('x-powered-by');
app.use(express.json({ limit: '256kb' }));
app.use(createServerHardening());
```

Remove any recovery catch that silently writes demo state after a JSON parse error. Use `readJsonStore(path, { initialize: initialState })` only when the file is genuinely missing. Replace direct writes with `writeJsonStore(path, state)`. This JSON helper is single-writer only; serialize writes or migrate to SQLite for concurrent updates.

## Remote access

Remote mode is disabled by default. Do not expose the service on a LAN for routine phone-local use. If remote mode is explicitly needed, set `OSP_ALLOW_REMOTE=1` and `OSP_ACCESS_TOKEN` to a random secret of at least 32 characters. HTTPS, user authentication, authorization, and deployment review are still required.

## Verification status

This patch has not been integrated into the original server or run against the complete app. Validate with Node.js 20+: `node --check patch/server-hardening.mjs` and `node --check patch/safe-json-store.mjs`, then run the full app build and API regression tests. No hardware, modem, RF, SMS, voice, battery, thermal, CM5, or PCB test is claimed.

## Remaining limitations

- Rate limiting is in-memory and per process.
- Localhost access is not user authentication.
- Origin validation is not a replacement for authentication/authorization.
- JSON backup helper assumes a single writer. Prefer SQLite/PostgreSQL transactions for concurrent requests.
- CSP may need adjustment to match the app's actual asset and API policy.
