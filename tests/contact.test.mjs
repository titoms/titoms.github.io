import assert from 'node:assert/strict';
import { afterEach, test } from 'node:test';
import worker from '../src/worker.ts';

const originalFetch = globalThis.fetch;
afterEach(() => { globalThis.fetch = originalFetch; });
const env = { ASSETS: { fetch: async () => new Response('asset') }, RESEND_API_KEY: 'test-key', ADMIN_EMAIL: 'owner@example.test' };
const url = 'https://fullstackchris.dev/api/contact/diagnostic';
const payload = { name: 'Alice', email: 'alice@example.test', company: 'PME', need: 'Diagnostic', message: 'Nous traitons chaque semaine des demandes manuelles.' };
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
  globalThis.fetch = async (_url, init) => { sent = JSON.parse(init.body); return new Response('{}', { status: 200 }); };
  const response = await worker.fetch(post({ ...payload, message: '<script>Bonjour</script> et notre besoin métier détaillé.' }), env);
  assert.equal(response.status, 200);
  assert.equal(sent.to[0], env.ADMIN_EMAIL);
  assert.match(sent.text, /<script>Bonjour/);
  assert.doesNotMatch(sent.html, /<script>/);
});

test('diagnostic contact fails closed when email is not configured', async () => {
  const response = await worker.fetch(post(payload), { ASSETS: env.ASSETS });
  assert.equal(response.status, 503);
});
