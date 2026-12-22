"""Insert the localized overview diagrams at the first section boundary."""
from pathlib import Path

root = Path(__file__).resolve().parents[1] / 'src' / 'content' / 'blog'
topics = {
    'autonomous-ai-coding-agents-github-workflow': 'issue',
    'securiser-agents-code-opencode-isolation': 'security',
    'migrating-javascript-to-typescript-react-guide': 'migration',
    'ai-generated-prototype-to-production-ready-app': 'production',
}
for slug, kind in topics.items():
    for file in root.glob(f'*/{slug}.mdx'):
        text = file.read_text(encoding='utf-8')
        if '<ProcessSteps' in text:
            continue
        front_end = text.find('\n---', 4)
        if front_end < 0:
            raise SystemExit(f'No frontmatter end: {file}')
        insert = "\nimport ProcessSteps from '../../../components/diagrams/ProcessSteps.astro';\n"
        text = text[:front_end + 4] + insert + text[front_end + 4:]
        heading = text.find('\n## ', front_end + len(insert))
        if heading < 0:
            raise SystemExit(f'No section heading: {file}')
        diagram = f'\n<ProcessSteps kind="{kind}" locale="{file.parent.name}" />\n'
        text = text[:heading] + diagram + text[heading:]
        file.write_text(text, encoding='utf-8')
        print(file.relative_to(root))
