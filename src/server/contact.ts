import type { Env } from './env.ts';
import { sendEmail } from './lib/mailer.ts';

const headers = { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' };
const respond = (status: number, message: string) => new Response(JSON.stringify({ message }), { status, headers });
const clean = (value: unknown, limit: number) => typeof value === 'string' ? value.trim().slice(0, limit) : '';

export async function handleContactRequest(request: Request, env: Env): Promise<Response> {
  if (request.method !== 'POST') return respond(405, 'Méthode non autorisée.');
  const origin = request.headers.get('Origin');
  if (origin) {
    try { if (new URL(origin).host !== new URL(request.url).host) return respond(403, 'Origine non autorisée.'); }
    catch { return respond(403, 'Origine non autorisée.'); }
  }
  if (!request.headers.get('Content-Type')?.startsWith('application/json')) return respond(415, 'Format non pris en charge.');
  if (Number(request.headers.get('Content-Length') || 0) > 4096) return respond(413, 'Message trop long.');
  const raw = await request.text();
  if (raw.length > 4096) return respond(413, 'Message trop long.');
  let data: Record<string, unknown>;
  try { data = JSON.parse(raw); } catch { return respond(400, 'Données invalides.'); }
  if (!data || typeof data !== 'object' || Array.isArray(data)) return respond(400, 'Données invalides.');
  if (clean(data.website, 200)) return respond(200, 'Demande reçue.');

  const name = clean(data.name, 120);
  const email = clean(data.email, 254);
  const company = clean(data.company, 120);
  const need = clean(data.need, 120);
  const message = clean(data.message, 1800);
  if (!name || !company || !need || message.length < 20 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return respond(400, 'Complétez les champs requis et décrivez votre besoin en 20 caractères minimum.');
  }
  if (!env.ADMIN_EMAIL || !env.RESEND_API_KEY || !env.EMAIL_FROM) return respond(503, 'Le formulaire est temporairement indisponible.');
  if (!env.TURNSTILE_SECRET_KEY || !env.CONTACT_RATE_LIMITER) return respond(503, 'Le formulaire est temporairement indisponible.');
  const ip = request.headers.get('CF-Connecting-IP') || 'unknown';
  try {
    const { success } = await env.CONTACT_RATE_LIMITER.limit({ key: `diagnostic:${ip}` });
    if (!success) return new Response(JSON.stringify({ message: 'Trop de demandes. Réessayez dans une minute.' }), { status: 429, headers: { ...headers, 'Retry-After': '60' } });
  } catch { return respond(503, 'Le formulaire est temporairement indisponible.'); }

  const token = clean(data.turnstileToken, 2048);
  if (!token) return respond(400, 'Vérification de sécurité requise.');
  let verified: { success?: boolean; hostname?: string };
  try {
    const response = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
      method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams({ secret: env.TURNSTILE_SECRET_KEY, response: token, remoteip: ip }),
      signal: AbortSignal.timeout(8000),
    });
    if (!response.ok) return respond(502, 'Vérification temporairement indisponible.');
    verified = await response.json();
  } catch { return respond(502, 'Vérification temporairement indisponible.'); }
  const host = new URL(request.url).hostname;
  if (!verified.success || verified.hostname !== host) return respond(403, 'Vérification invalide ou expirée.');

  const content = [`Nom : ${name}`, `Email : ${email}`, `Entreprise : ${company}`, `Besoin : ${need}`, '', message].join('\n');
  const result = await sendEmail(env, { to: env.ADMIN_EMAIL, subject: 'Demande de diagnostic IA', text: content, html: `<pre style="white-space:pre-wrap;font-family:Arial,sans-serif">${content.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]!)}</pre>` });
  return result.ok ? respond(200, 'Demande reçue.') : respond(502, 'Envoi impossible. Réessayez ou utilisez le lien de contact.');
}
