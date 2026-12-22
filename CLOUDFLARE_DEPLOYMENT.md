# Cloudflare Workers Static Assets Deployment

The target architecture is an Astro static build served by a Cloudflare Worker with Static Assets. The Worker owns `/api/*`, including `/api/health`, `/api/newsletter/subscribe` and `/api/contact/diagnostic`. This document describes the target and preproduction checks; it does not mean the production domain already uses that Worker.

## Routing verified on 22 December 2026

| Host / path | Current observation | Target after manual cutover |
| --- | --- | --- |
| `titoms.github.io/*` | GitHub Pages static site; `/api/health` returns 404 | Static fallback only; no Worker API |
| `fullstackchris.dev/` | Cloudflare-proxied page, HTTP 200 | Worker Static Assets |
| `fullstackchris.dev/api/health` | HTTP 404 | Worker returns `{ "ok": true, "service": "fullstackchris-api" }` |
| Documented `*.workers.dev/api/health` URL | HTTP 404 | Confirm the actual preview hostname and deployment before using it |

GitHub Pages reports `cname: null` via its API. Cloudflare response headers alone do not identify the upstream for `fullstackchris.dev`; the 404 on `/api/health` establishes that the expected Worker API is not active there. The GitHub Actions Pages workflow deploys on a push to `main` or manual dispatch. The PR validation workflow only tests and builds. Neither a branch push nor this Draft PR deploys the Worker. `wrangler.jsonc` sends `/api/*` to `src/worker.ts` first, then uses `env.ASSETS.fetch` for other paths. GitHub Pages cannot serve that API; the diagnostic form uses a same-origin `/api/contact/diagnostic` request and will work only on a host routed to the configured Worker.

## Diagnostic form build and runtime configuration

`PUBLIC_TURNSTILE_SITE_KEY` is a public **build-time** value. Set it in the Cloudflare build environment for every build that includes the diagnostic page. GitHub Actions reads the repository variable `PUBLIC_TURNSTILE_SITE_KEY` in both `validate.yml` and `static.yml`; the variable was absent at the time of this review. A missing value leaves the form disabled. Do not put the private key in a `PUBLIC_` variable. The Turnstile widget must allow the exact hostname used for each test, including the preview hostname; use a separate test widget if needed.

Set these **runtime** Worker values in the intended environment, without committing their values:

| Name | Type | Use |
| --- | --- | --- |
| `TURNSTILE_SECRET_KEY` | Secret | Server-side Siteverify; response hostname must match the request hostname |
| `RESEND_API_KEY` | Secret | Send the diagnostic email via Resend |
| `EMAIL_FROM` | Variable | Sender on a domain verified in Resend |
| `ADMIN_EMAIL` | Variable or secret | Destination for requests |
| `CONTACT_RATE_LIMITER` | Wrangler binding | Five requests per 60 seconds per IP, as declared in `wrangler.jsonc` |

The Worker currently lists only the Beehiiv secrets. `TURNSTILE_SECRET_KEY` and `RESEND_API_KEY` were **not** present in `wrangler secret list` on 22 December 2026. Runtime `EMAIL_FROM`, `ADMIN_EMAIL`, Cloudflare build variables, the Turnstile widget's hostname list and Resend domain verification could not be confirmed through the read-only checks. Configure and verify them in the target Cloudflare/Resend dashboards before testing the form. Never paste key values into PR comments or test logs.

The contact route rejects missing configuration, invalid or expired Turnstile tokens, hostname mismatch and rate-limit failures. `EMAIL_FROM` is required; the contact form will return 503 if it is absent. `src/server/lib/mailer.ts` sends to `https://api.resend.com/emails` only after successful verification. The page's CSP allows the Turnstile script/frame and the form sends to its own origin.

## Preproduction checklist (manual; no production DNS change)

1. Confirm the intended Cloudflare Worker/environment and actual preview URL. Inspect that the latest build includes `dist/diagnostic-ia/index.html` and the public site key. Keep production DNS unchanged.
2. Add the public site key to the Cloudflare **build** environment and GitHub Actions repository variable if the Pages build must render the widget. Add the matching private key as a Worker secret in the preview environment. Confirm the widget permits the preview hostname.
3. Configure `RESEND_API_KEY`, `EMAIL_FROM` and `ADMIN_EMAIL` for preview. Verify the sender domain in Resend; use an authorised test recipient. Confirm `CONTACT_RATE_LIMITER` is bound. Do not reuse production credentials unless intended.
4. On the preview URL, request `/api/health` and expect HTTP 200 with the JSON shown below. Request `/fr/diagnostic-ia/`, `/diagnostic-ia/` and `/es/diagnostic-ia/`; confirm the widget loads without CSP errors.
5. Submit an authorised test request. Confirm one email arrives at `ADMIN_EMAIL` with the expected sender and no sensitive information in logs. Try a missing, invalid and expired token, a mismatched hostname, a Siteverify network failure and more than five requests per minute; verify the documented 400/403/502/429 responses and no email on failure. Use isolated test credentials and data.
6. Check static pages, assets, canonical/hreflang, sitemap, newsletter, redirects and API responses on preview. Only after human review and a separate go-live decision should the domain be routed to the Worker. Do not run `cf:deploy` or change DNS as part of this PR.

Do not deploy from this document until the Cloudflare temporary URL has been tested. Keep GitHub Pages active during the migration.

## Cloudflare setup

Cloudflare build settings:

```text
Build command:
pnpm run build

Deploy command:
pnpm exec wrangler deploy
```

If Cloudflare asks for a non-production branch deploy command:

```text
pnpm exec wrangler versions upload
```

The static asset output directory is configured in `wrangler.jsonc`, not in the Cloudflare UI:

```jsonc
"assets": {
  "binding": "ASSETS",
  "directory": "./dist"
}
```

`assets.directory` must stay as `./dist` because Astro builds to `dist`.

## Local test

Install dependencies:

```bash
pnpm install
```

Build and run the Worker locally:

```bash
pnpm run build
pnpm exec wrangler dev
```

Or use the combined script:

```bash
pnpm run cf:dev
```

Then test:

```text
/
/api/health
/api/newsletter/subscribe
```

Expected health response:

```json
{ "ok": true, "service": "fullstackchris-api" }
```

## Secrets

Do not commit secrets.

For local Worker development:

1. Copy `.dev.vars.example` to `.dev.vars`.
2. Fill real values locally.
3. Keep `.dev.vars` uncommitted.

Required variables:

```text
BEEHIIV_API_KEY
BEEHIIV_PUBLICATION_ID
```

Optional variables:

```text
BEEHIIV_API_BASE_URL=https://api.beehiiv.com
DEBUG_BEEHIIV=true
BEEHIIV_CUSTOM_FIELDS_ENABLED=true
```

For Cloudflare, add these as Worker secrets/environment variables:

```text
BEEHIIV_API_KEY
BEEHIIV_PUBLICATION_ID
BEEHIIV_API_BASE_URL
DEBUG_BEEHIIV
BEEHIIV_CUSTOM_FIELDS_ENABLED
```

Do not use `PUBLIC_` prefixes for beehiiv values. `PUBLIC_` Astro variables are bundled into frontend code.

`BEEHIIV_API_BASE_URL` can be omitted unless beehiiv changes its host. If it is set, use the host only:

```text
https://api.beehiiv.com
```

Do not set it to a subscriptions endpoint. The Worker appends:

```text
/v2/publications/{publicationId}/subscriptions
```

To temporarily debug beehiiv configuration in Cloudflare:

1. Set `DEBUG_BEEHIIV=true` on the Worker.
2. Redeploy if the Cloudflare UI requires it for variable changes.
3. Run the PowerShell smoke tests below.
4. Remove `DEBUG_BEEHIIV` or set it to `false` before production use.
5. Redeploy again if needed.

Debug mode never returns the API key, but it can return a sanitized beehiiv error body. Keep it disabled outside short troubleshooting windows.

## Newsletter endpoint

The custom form posts to:

```text
POST /api/newsletter/subscribe
```

The browser only sends form data. The Worker calls beehiiv server-side using the private API key.

Success copy intentionally says:

```text
Check your inbox to confirm your subscription.
```

This remains correct if beehiiv double opt-in is enabled and the subscriber is pending confirmation.

The Worker first sends the minimal beehiiv subscription payload:

```json
{
  "email": "user@example.com",
  "reactivate_existing": false,
  "send_welcome_email": false,
  "utm_source": "cloudflare-test",
  "utm_medium": "organic",
  "utm_campaign": "ai_clarity_newsletter",
  "double_opt_override": "not_set"
}
```

Do not enable custom fields until the minimal subscription works.

To use optional custom fields:

1. In beehiiv, open `Audience  Custom Fields  Create field`.
2. Create `Interest` as Text/String.
3. Create `Source` as Text/String.
4. Make sure the API key can read custom fields if you plan to call `/api/newsletter/custom-fields`.
5. Set `BEEHIIV_CUSTOM_FIELDS_ENABLED=true` in Cloudflare only after the fields exist.

beehiiv discards custom fields that do not already exist in the publication. The Worker checks for `Interest` before sending custom fields, and only sends `Source` when that field exists too.

## PowerShell smoke tests

Use the deployed temporary Worker URL first. These commands are safe to run from PowerShell and do not expose secrets.

```powershell
Invoke-RestMethod -Uri "https://fullstackchris.christophe-crognier.workers.dev/api/health" -Method GET
```

```powershell
Invoke-RestMethod -Uri "https://fullstackchris.christophe-crognier.workers.dev/api/newsletter/debug-config" -Method GET
```

```powershell
Invoke-RestMethod -Uri "https://fullstackchris.christophe-crognier.workers.dev/api/newsletter/subscribe" -Method POST -ContentType "application/json" -Body '{"email":"test@example.com","source":"cloudflare-test","interest":"AI workflows","honeypot":""}'
```

When `DEBUG_BEEHIIV=true`, a failing subscription response may include:

```json
{
  "success": false,
  "message": "We could not subscribe you right now. Please try again later.",
  "debug": {
    "beehiivStatus": 401,
    "beehiivBody": "..."
  }
}
```

If debug mode is disabled, the public frontend response remains generic.

## Domain migration

Keep GitHub Pages active during testing.

Test on the Cloudflare temporary domain first. Do not change DNS until:

- Homepage works.
- Images work.
- Legal pages work.
- `/api/health` works.
- Newsletter endpoint works with a test email.
- No beehiiv API key appears in built frontend files.

Only then connect `fullstackchris.dev` to Cloudflare.

After the migration is complete, remove the custom domain from GitHub Pages so both platforms do not compete for the same hostname.

## Image checks

Astro emits imported `src/assets` images under `dist/_astro`.

Files in `public/` must be referenced from root:

```text
public/og-image.png -> /og-image.png
public/favicon.ico -> /favicon.ico
```

Never reference `/public/...` from app code.

If images are broken on Cloudflare:

1. Confirm `pnpm run build` produced `dist/_astro`.
2. Confirm `wrangler.jsonc` points to `./dist`.
3. Open the failed image URL in the browser network tab.
4. If a URL contains an old repo base path, remove any stale Astro `base` config.
5. Redeploy after confirming the full `dist` directory is uploaded.
