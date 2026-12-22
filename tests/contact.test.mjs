import assert from 'node:assert/strict';
import { afterEach, test } from 'node:test';
import worker from '../src/worker.ts';

const originalFetch = globalThis.fetch;
const originalError = console.error;
afterEach(() => { globalThis.fetch = originalFetch; console.error = originalError; });
const env = { ASSETS: { fetch: async () => new Response('asset') }, RESEND_API_KEY: 'test-key', EMAIL_FROM: 'Site <verified@example.test>', ADMIN_EMAIL: 'owner@example.test', TURNSTILE_SECRET_KEY: 'test-secret', CONTACT_RATE_LIMITER: { limit: async () => ({ success: true }) } };
const url = 'https://fullstackchris.dev/api/contact/diagnostic';
const payload = { name: 'Alice', email: 'alice@example.test', company: 'PME', need: 'Express', message: 'Nous traitons chaque semaine des demandes manuelles.', turnstileToken: 'test-token' };
const post = (body, headers = {}) => new Request(url, { method: 'POST', headers: { 'Content-Type': 'application/json', Origin: 'https://fullstackchris.dev', ...headers }, body: JSON.stringify(body) });

test('diagnostic contact rejects invalid requests without sending email', async () => {
  let calls = 0;
  globalThis.fetch = async () => { calls++; return new Response('{}'); };
  assert.equal((await worker.fetch(new Request(url), env)).status, 405);
  assert.equal((await worker.fetch(post({ ...payload, email: 'bad' }), env)).status, 400);
  assert.equal((await worker.fetch(post(payload, { Origin: 'https://other.example' }), env)).status, 403);
  assert.equal(calls, 0);
});

test('diagnostic contact sends escaped email once and reports success', async () => {
  let sent;
  globalThis.fetch = async (target, init) => { if (String(target).includes('siteverify')) return Response.json({ success: true, hostname: 'fullstackchris.dev' }); sent = JSON.parse(init.body); return new Response('{}', { status: 200 }); };
  const response = await worker.fetch(post({ ...payload, message: '<script>Bonjour</script> et notre besoin métier détaillé.' }), env);
  assert.equal(response.status, 200);
  assert.equal(sent.to[0], env.ADMIN_EMAIL);
  assert.match(sent.text, /<script>Bonjour/);
  assert.doesNotMatch(sent.html, /<script>/);
});

test('diagnostic contact fails closed when email is not configured', async () => {
  const logs = [];
  console.error = (...args) => logs.push(args);
  const response = await worker.fetch(post(payload), { ASSETS: env.ASSETS });
  assert.equal(response.status, 503);
  assert.equal((await worker.fetch(post(payload), { ...env, EMAIL_FROM: undefined })).status, 503);
  assert.deepEqual(logs.at(-1), ['[diagnostic-contact]', { reason: 'missing_binding', names: ['EMAIL_FROM'] }]);
  assert.doesNotMatch(JSON.stringify(logs), /test-key|test-secret|owner@example\.test|alice@example\.test/);
});

test('diagnostic contact rejects missing, invalid and expired challenge tokens', async () => {
  let emails = 0;
  globalThis.fetch = async (target) => { if (!String(target).includes('siteverify')) emails++; return Response.json({ success: false, 'error-codes': ['timeout-or-duplicate'] }); };
  assert.equal((await worker.fetch(post({ ...payload, turnstileToken: '' }), env)).status, 400);
  assert.equal((await worker.fetch(post(payload), env)).status, 403);
  assert.equal(emails, 0);
});

test('diagnostic contact handles challenge network errors and rate limit', async () => {
  const logs = [];
  console.error = (...args) => logs.push(args);
  globalThis.fetch = async () => { throw new Error('network'); };
  assert.equal((await worker.fetch(post(payload), env)).status, 502);
  const limited = await worker.fetch(post(payload), { ...env, CONTACT_RATE_LIMITER: { limit: async () => ({ success: false }) } });
  assert.equal(limited.status, 429);
  assert.equal(limited.headers.get('Retry-After'), '60');
  const brokenLimiter = await worker.fetch(post(payload), { ...env, CONTACT_RATE_LIMITER: { limit: async () => { throw new Error('secret context'); } } });
  assert.equal(brokenLimiter.status, 503);
  assert.deepEqual(logs.at(-1), ['[diagnostic-contact]', { reason: 'rate_limiter_error' }]);
  assert.doesNotMatch(JSON.stringify(logs), /secret context/);
});

test('diagnostic contact reports a Resend failure without logging message or recipient', async () => {
  const logs = [];
  console.error = (...args) => logs.push(args);
  globalThis.fetch = async (target) => String(target).includes('siteverify')
    ? Response.json({ success: true, hostname: 'fullstackchris.dev' })
    : new Response('{"message":"owner@example.test"}', { status: 422 });
  assert.equal((await worker.fetch(post(payload), env)).status, 502);
  assert.deepEqual(logs.at(-1), ['[diagnostic-contact]', { reason: 'resend_error', status: 422 }]);
  assert.doesNotMatch(JSON.stringify(logs), /owner@example\.test|alice@example\.test|test-key/);
});
