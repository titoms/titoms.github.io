# Cloudflare Workers Static Assets Deployment

Astro builds static assets for the existing `fullstackchris` Worker. Its `src/worker.ts` owns `/api/*`, including `/api/health`, `/api/newsletter/subscribe` and `/api/contact/diagnostic`. Do not create another Worker.

## Routing verified on 22 December 2026

| Host / path | Observation on 22 December 2026 |
| --- | --- | --- |
| `titoms.github.io/*` | GitHub Pages static site; no Worker API |
| `fullstackchris.dev/` and `/api/health` | HTTP 200; health returns the `fullstackchris-api` signature |
| Branch alias `feat-fsc-business-2027-1-fullstackchris.christophe-crognier.workers.dev` | HTTP 200 for pages and `/api/health`; points to a branch Worker version, not a separate Worker |
| Branch alias | Check the current version ID before every test; the alias changes after each upload |

The production hostname currently serves a matching Worker health response. `wrangler.jsonc` sends `/api/*` to `src/worker.ts` first, then serves other paths from `env.ASSETS`. The Cloudflare GitHub integration built PR head `5d00bab2ca49b0a5807f96b430fd4097d3ee0ee4` and uploaded version `9afca713-e21c-4ba0-a343-5283dad47955` without activating it in production. A push to the feature branch uploads another version automatically. GitHub Actions Pages deploys on `main` or manual dispatch. Confirm the production branch and branch build settings in the Cloudflare dashboard before publication.

**Version URLs can use production bindings and external services.** An alias or version URL is suitable for read-only checks and rejected-input tests, but real contact or newsletter submissions require deliberately isolated/test credentials and an authorised recipient. Do not send live test traffic merely because the URL says preview.

## Diagnostic form build and runtime configuration

`PUBLIC_TURNSTILE_SITE_KEY` is a public **build-time** value. Set it in the Cloudflare GitHub build environment for the branch and production builds. GitHub Actions also reads the repository variable in `validate.yml` and `static.yml`. The widget is visible in the branch build made after this variable was added. A runtime Worker variable cannot fix an already built page. Keep `TURNSTILE_SECRET_KEY` private. The widget must allow the exact hostname used for each test; a dedicated test widget is preferable.

Set these **runtime** Worker values in the intended environment, without committing their values:

| Name | Type | Use |
| --- | --- | --- |
| `TURNSTILE_SECRET_KEY` | Secret | Server-side Siteverify; response hostname must match the request hostname |
| `RESEND_API_KEY` | Secret | Send the diagnostic email via Resend |
| `EMAIL_FROM` | Nonsecret Wrangler variable | Sender on a domain verified in Resend |
| `ADMIN_EMAIL` | Secret | Destination for requests |
| `CONTACT_RATE_LIMITER` | Wrangler binding | Five requests per 60 seconds per IP, as declared in `wrangler.jsonc` |

Version `76cb0b3f-462c-4ede-a65d-6aa05efb02ff` (alias on 22 December 2026 after the Turnstile build-variable change) displays the widget but **lacks `EMAIL_FROM`**. A complete fictitious request with an invalid token returns HTTP 503 on both alias and exact Version URL. Earlier version `815da03a-8b9e-4f13-88c9-ccab6544feba` had `EMAIL_FROM` and returns HTTP 403 for the same invalid token. Both versions list `ADMIN_EMAIL`, `RESEND_API_KEY`, `TURNSTILE_SECRET_KEY` and `CONTACT_RATE_LIMITER`. The missing runtime binding is therefore the exact 503 cause; no Resend request is reached. The reason this particular upload omitted a Wrangler-declared variable is not visible from `wrangler versions view`: check the build's checkout SHA, upload command and Previews Base settings in Cloudflare. Do not treat `keep_vars: true` or a Production binding as proof that a branch version contains it. Never paste secret values into PR comments or logs.

For each new upload, use `pnpm exec wrangler versions list --json` to identify the latest version with `workers/alias: feat-fsc-business-2027-1`, then `pnpm exec wrangler versions view <version-id> --json` to inspect **binding names and types only**. The alias is a legacy Version URL, which uses that version's bindings and can share production resources. It is not an isolated Worker Preview. [Cloudflare distinguishes Version URLs from Worker Previews](https://developers.cloudflare.com/workers/versions-and-deployments/version-urls/).

The contact route rejects missing configuration, invalid or expired Turnstile tokens, hostname mismatch and rate-limit failures. `EMAIL_FROM` is required; the contact form will return 503 if it is absent. `src/server/lib/mailer.ts` sends to `https://api.resend.com/emails` only after successful verification. The page's CSP allows the Turnstile script/frame and the form sends to its own origin.

## Preproduction checklist (manual; no production DNS change)

1. In Workers & Pages > `fullstackchris` > Settings > Builds, confirm the production branch, branch preview/upload command and build-time `PUBLIC_TURNSTILE_SITE_KEY`. Keep DNS unchanged. A feature push must upload a version only, never deploy it to production.
2. Set the public site key in the Cloudflare **build** environment and GitHub Actions repository variable if the Pages build must render the widget. Confirm the matching private secret and allowed preview hostname in Turnstile.
3. Upload the reviewed branch as a version of the existing Worker. Confirm `EMAIL_FROM`, `CONTACT_RATE_LIMITER` and the required secret binding names on that version; verify the sender domain in Resend. Do not print secret values.
4. On the preview URL, request `/api/health` and expect HTTP 200 with the JSON shown below. Request `/fr/diagnostic-ia/`, `/diagnostic-ia/` and `/es/diagnostic-ia/`; confirm the widget loads without CSP errors.
5. With a dedicated test widget, isolated Resend/Beehiiv credentials and an authorised recipient, submit one fictitious request and verify its receipt. Test missing, invalid and expired tokens, hostname mismatch, Siteverify network failure and rate limit; expect 400/403/502/429 as applicable and no email on failure. Unit tests cover these cases without external calls.
6. Check static pages, assets, canonical/hreflang, sitemap, newsletter, redirects and API responses on the branch URL. Record the currently deployed version ID immediately before a production deployment so it can be restored. Do not run `cf:deploy`, merge or change DNS as part of this PR.

The current branch URL shares production Worker resources. Do not use it for successful external-service tests until test isolation is confirmed.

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

Required local Worker values for all API routes:

```text
BEEHIIV_API_KEY
BEEHIIV_PUBLICATION_ID
TURNSTILE_SECRET_KEY
RESEND_API_KEY
ADMIN_EMAIL
EMAIL_FROM
```

Optional variables:

```text
BEEHIIV_API_BASE_URL=https://api.beehiiv.com
DEBUG_BEEHIIV=true
BEEHIIV_CUSTOM_FIELDS_ENABLED=true
```

For Cloudflare, retain these Worker secrets and optional variables:

```text
BEEHIIV_API_KEY
BEEHIIV_PUBLICATION_ID
BEEHIIV_API_BASE_URL
DEBUG_BEEHIIV
BEEHIIV_CUSTOM_FIELDS_ENABLED
TURNSTILE_SECRET_KEY
RESEND_API_KEY
ADMIN_EMAIL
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

Use the branch alias for read-only checks and rejected-input tests. Replace the hostname with the alias shown on the current PR build; never paste secret values into commands or logs.

```powershell
Invoke-RestMethod -Uri "https://feat-fsc-business-2027-1-fullstackchris.christophe-crognier.workers.dev/api/health" -Method GET
```

```powershell
Invoke-RestMethod -Uri "https://feat-fsc-business-2027-1-fullstackchris.christophe-crognier.workers.dev/api/newsletter/debug-config" -Method GET
```

```powershell
Invoke-RestMethod -Uri "https://feat-fsc-business-2027-1-fullstackchris.christophe-crognier.workers.dev/api/newsletter/subscribe" -Method POST -ContentType "application/json" -Body '{"email":"invalid","source":"preproduction-rejection-test","interest":"AI workflows","honeypot":""}'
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

## Production release and rollback

The production hostname already returns the Worker health signature. Do not alter DNS for this PR. Before a later, separately approved production release, record the active Worker version ID and current deployment percentage from Cloudflare Deployments. Confirm the new version is the reviewed PR commit and that build-time Turnstile configuration is present. Deploy that version only after approval.

If the release fails, use Workers & Pages > `fullstackchris` > Deployments to restore the recorded previous version, or use `pnpm exec wrangler rollback` after checking its target and confirmation prompt. Verify `/api/health`, key pages, contact availability and newsletter after rollback. A Worker rollback does not revert external emails, Beehiiv subscriptions, secrets, DNS or data migrations. Disable automatic production builds temporarily if they would immediately redeploy the failed commit, then investigate in a new branch.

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
