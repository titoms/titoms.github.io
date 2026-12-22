/** Validate every localized cover and its built Open Graph preview. */
import { readdir, readFile, stat } from 'node:fs/promises';
import { join } from 'node:path';
import sharp from 'sharp';

const root = new URL('..', import.meta.url).pathname.replace(/^\/(?:[A-Za-z]:)/, (match) => match.slice(1));
const content = join(root, 'src', 'content', 'blog');
const covers = join(root, 'public', 'blog-covers');
const dist = join(root, 'dist');
const topics = new Set();
let entries = 0;
for (const locale of ['en', 'fr', 'es']) {
  for (const name of (await readdir(join(content, locale))).filter((file) => file.endsWith('.mdx'))) {
    entries++;
    const slug = name.slice(0, -4);
    topics.add(slug);
    const source = await readFile(join(content, locale, name), 'utf8');
    if (!source.includes(`coverImage: "/blog-covers/${slug}.webp"`)) throw new Error(`${locale}/${slug}: cover mismatch`);
    const prefix = locale === 'en' ? '' : locale;
    const html = await readFile(join(dist, prefix, 'blog', slug, 'index.html'), 'utf8');
    const og = `https://fullstackchris.dev/blog-covers/${slug}-og.jpg`;
    if (!html.includes(`property="og:image" content="${og}"`) || !html.includes(`name="twitter:image" content="${og}"`)) throw new Error(`${locale}/${slug}: OG mismatch`);
  }
}
for (const slug of topics) {
  for (const [file, width, height, max] of [[`${slug}.webp`, 640, 360, 180_000], [`${slug}-og.jpg`, 1200, 630, 300_000]]) {
    const full = join(covers, file);
    const metadata = await sharp(full).metadata();
    if (metadata.width !== width || metadata.height !== height || (await stat(full)).size > max) throw new Error(`${file}: size or dimensions`);
  }
}
for (const slug of ['ai-assisted-development-without-building-a-mess', 'ai-generated-prototype-to-production-ready-app', 'legacy-desktop-app-to-typescript-react']) {
  const source = await sharp(join(covers, `${slug}-source.webp`)).metadata();
  if (source.width !== 1200 || source.height !== 675) throw new Error(`${slug}: native source dimensions`);
}
if (topics.size !== 20 || entries !== 54) throw new Error(`Unexpected inventory: ${topics.size} topics, ${entries} entries`);
console.log(`${topics.size} subjects / ${entries} pages: WebP, OG, dimensions and weights OK`);
