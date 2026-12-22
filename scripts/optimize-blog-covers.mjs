/** Build 640×360 WebP cards and 1200×630 JPEG social previews from source art. */
import { stat } from 'node:fs/promises';
import { join } from 'node:path';
import sharp from 'sharp';

const root = new URL('../public/blog-covers/', import.meta.url).pathname.replace(/^\/(?:[A-Za-z]:)/, (match) => match.slice(1));
const sources = {
  'ai-assisted-development-without-building-a-mess': null,
  'ai-clarity-framework-mvp-roadmap': 'ai-clarity-framework-mvp-roadmap.svg',
  'ai-coding-agent-security-checklist': 'ai-coding-agent-security-checklist.svg',
  'ai-generated-prototype-to-production-ready-app': null,
  'auditer-application-generee-ia-production': 'auditer-application-generee-ia-production.svg',
  'autonomous-ai-coding-agents-github-workflow': 'autonomous-ai-coding-agents-github-workflow.svg',
  'claude-code-workflows': 'claude-workflows.svg',
  'formation-ia-automatisation-developpement-sur-mesure': 'approach-choice.svg',
  'former-equipe-claude-code-codex-2026': 'former-equipe-claude-code-codex-2026.svg',
  'harness-engineering-agents-ia-fiables': 'harness-engineering-agents-ia-fiables.svg',
  'how-much-does-an-mvp-cost': 'mvp-cost.svg',
  'identifier-processus-automatisables-ia-pme': 'process-map.svg',
  'legacy-desktop-app-to-typescript-react': null,
  'local-ai-desktop-app-tauri-react': 'local-ai-tauri.svg',
  'migrating-javascript-to-typescript-react-guide': 'migrating-javascript-to-typescript-react-guide.svg',
  'react-typescript-node-mvp-stack': 'react-typescript-node-mvp-stack.svg',
  'securiser-agents-code-opencode-isolation': 'securiser-agents-code-opencode-isolation.svg',
  'setup-developpement-ia-omarchy-codex-claude-opencode': 'setup-developpement-ia-omarchy-codex-claude-opencode.svg',
  'typescript-6-react-node-changements': 'typescript-6-react-node-changements.svg',
  'workflow-metier-ia-prototype': 'workflow-prototype.svg',
};
const nativeInputs = Object.fromEntries(process.argv.slice(2).map((arg) => {
  const at = arg.indexOf('=');
  if (at < 1) throw new Error('Expected slug=source.png');
  return [arg.slice(0, at), arg.slice(at + 1)];
}));
const exists = async (path) => stat(path).then(() => true, () => false);

for (const [slug, source] of Object.entries(sources)) {
  const nativeSource = join(root, `${slug}-source.webp`);
  if (!source && nativeInputs[slug]) {
    await sharp(nativeInputs[slug]).resize(1200, 675, { fit: 'cover', position: 'centre' }).webp({ quality: 90, effort: 6 }).toFile(nativeSource);
  }
  const input = source ? join(root, source) : await exists(nativeSource) ? nativeSource : join(root, `${slug}.webp`);
  const out = join(root, `${slug}.webp`);
  if (input !== out) await sharp(input).resize(640, 360, { fit: 'cover', position: 'centre' }).webp({ quality: 84, effort: 6 }).toFile(out);
  await sharp(input).resize(1200, 630, { fit: 'cover', position: 'centre' }).jpeg({ quality: 84, mozjpeg: true }).toFile(join(root, `${slug}-og.jpg`));
  const card = (await stat(out)).size;
  const og = (await stat(join(root, `${slug}-og.jpg`))).size;
  if (card > 180_000 || og > 300_000) throw new Error(`${slug}: oversized asset (${card}, ${og})`);
  console.log(`${slug}: card ${Math.round(card / 1024)} KiB, OG ${Math.round(og / 1024)} KiB`);
}
