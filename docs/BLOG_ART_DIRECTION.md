# Direction artistique des articles — Fullstackchris

[Planche de contact des 20 couvertures](blog-cover-contact-sheet.webp)

## Inventaire et partage

L'inventaire du 22 décembre 2026 contient **20 sujets originaux et 54 fichiers MDX**. Le slug est commun aux traductions disponibles ; chaque version référence le même `/blog-covers/<slug>.webp`. Trois sujets n'existent qu'en anglais : `ai-generated-prototype-to-production-ready-app`, `legacy-desktop-app-to-typescript-react`, `local-ai-desktop-app-tauri-react`. Aucune image ne contient de texte à traduire.

| Sujet | Langues | Catégorie | Représentation |
| --- | --- | --- | --- |
| AI-assisted development without a mess | EN/FR/ES | IA | Illustration native : exigences, code, tests, revue |
| AI Clarity MVP roadmap | EN/FR/ES | Formation | Diagramme de priorisation en branches |
| Coding agent security checklist | EN/FR/ES | IA | Checklist et frontière de protection |
| AI prototype to production | EN | Étude de projet | Illustration native : trois portes de contrôle |
| Audit d'application générée par IA | EN/FR/ES | IA | Audit et sorties de décision |
| GitHub issue to PR | EN/FR/ES | IA | Chaîne d'étapes et boucle de reprise |
| Claude Code workflows | EN/FR/ES | IA | Orchestration de plusieurs étapes |
| Formation, automatisation ou outil | EN/FR/ES | Formation | Arbre de décision |
| Former une équipe à Claude Code/Codex | EN/FR/ES | Formation | Cours relié à deux exercices |
| Harness engineering | EN/FR/ES | IA | Trois modules reliés et contrôlés |
| Coût d'un MVP | EN/FR/ES | Formation | Courbe de coût et points d'estimation |
| Processus automatisables en PME | EN/FR/ES | IA | Carte de processus et exceptions |
| Legacy desktop to React | EN | Étude de projet | Illustration native : migration de données et interface |
| Local AI with Tauri | EN | Étude de projet | Application et inférence locale |
| Migrer JavaScript vers TypeScript | EN/FR/ES | Formation | Contrat de données et modules typés |
| React/TypeScript/Node MVP stack | EN/FR/ES | Web | Couches techniques |
| Isolation OpenCode | EN/FR/ES | IA | Deux zones séparées par une frontière |
| Setup Linux multi-agents | EN/FR/ES | IA | Poste de travail à outils distincts |
| TypeScript 6 avec React/Node | EN/FR/ES | Web | Comparaison de deux états de code |
| Workflow métier IA | EN/FR/ES | IA | Étapes et boucle d'exception |

## Système visuel

- Fond graphite `#111318` à `#202a37`, texture en grille très discrète, 16:9. Composition centrée avec marge de sécurité pour le recadrage 1200:630.
- Accents par catégorie : IA et agents `#a78bfa`, développement web `#38bdf8`, études de projet `#34d399`, formations `#fbbf24`. Les traits secondaires restent ardoise et les surfaces gris bleuté.
- Les diagrammes expliquent une relation : séquence, branche, contrôle, frontière ou couches. Les illustrations natives décrivent une transition matérielle difficile à rendre avec des formes seules. Pas de robot, cerveau lumineux, texte pseudo-lisible, décoration arbitraire ou résultat client suggéré.
- Les couvertures sont décoratives dans les cartes : `alt=""` est correct puisque le titre adjacent nomme l'article. Les schémas dans le corps ont une légende et des étapes textuelles. Les quatre nouveaux schémas `ProcessSteps.astro` utilisent une liste ordonnée et s'empilent sur mobile.

## Prompts et références

Référence principale : les variables de `src/styles/global.css`, les quatre couleurs de catégorie de `BlogIndexView.astro`, les couvertures SVG déjà créées dans `scripts/generate-editorial-covers.py`. Aucune image externe ni identité de marque tierce n'a été utilisée comme référence. Les trois illustrations bitmap ont été générées avec le **skill officiel `imagegen` et l'outil natif**, sans API payante supplémentaire. Les SVG sont produits par `scripts/generate-topic-covers.py` et `scripts/generate-editorial-covers.py`.

Prompts natifs utilisés (sans image de référence) :

1. **Développement assisté par IA** — `Use case: stylized-concept. Asset type: 16:9 editorial blog cover for a professional full-stack developer site. Primary request: visualize an AI-assisted software development workflow without hype. Scene: a dark graphite workbench seen in restrained isometric perspective; a central code workspace connects to three distinct, physically plausible modules for requirements, automated tests, and human code review, with fine luminous violet traces showing flow. Style: sophisticated editorial 3D illustration blended with crisp technical line work, minimal and precise, mature European technology publication. Composition: wide 16:9, important objects centered with generous safe margins for 16:9 crop, no words. Palette: near-black #111318, muted violet #a78bfa, slate blue, small neutral silver highlights. Constraints: no people, no robots, no brains, no logos, no readable or pseudo text, no random dashboards, no glowing orb, no watermarks. Keep forms legible at thumbnail size.`
2. **Migration desktop** — `Use case: stylized-concept. Asset type: 16:9 blog cover for an article about modernizing a legacy desktop application with TypeScript, React and IndexedDB. Subject: two adjacent desktop application windows, left an older dense grey interface with rigid panels, right a refined dark modular interface; a clear migration bridge of data blocks between them. Style: precise editorial 3D illustration with architectural restraint and clean technical detail, not a screenshot. Dark charcoal background #111318, deep green #34d399 accents, slate and silver. Important forms centered with generous crop safe margins. No words, no pseudo text, no logos, no people, no robots, no brains, no random decoration, no watermark.`
3. **Prototype vers production** — `Use case: stylized-concept. Asset type: 16:9 blog cover for an article about turning an AI-generated prototype into a production-ready app. Subject: a small rough translucent application module moving through a sequence of three visible engineering gates: testing, security review, and deployment readiness, emerging as a solid well-structured module. Technical editorial illustration, crisp geometry, realistic material transitions, dark charcoal #111318 background, restrained emerald #34d399 highlights with slate. Composition wide with strong central silhouette and generous safe margins. No words, no pseudo text, no logos, no robots, no brains, no generic sparkles, no watermark.`

Pour chaque diagramme SVG, le prompt de conception est le couple **sujet + représentation** du tableau, avec la palette de catégorie, sans texte. Les formes exactes et coordonnées sont versionnées dans les deux scripts Python : elles sont reproductibles sans génération externe.

## Production et validation Content Factory

1. Regrouper les traductions par slug ; décider si le lecteur gagne à voir une séquence, un choix, une frontière ou une scène. Si la précision technique compte, produire un schéma SVG. Pour une transition visuelle, utiliser `imagegen` natif, sans texte dans l'image.
2. Exécuter `python scripts/generate-editorial-covers.py`, puis `python scripts/generate-topic-covers.py`. Pour une nouvelle image native, transmettre son PNG à `node scripts/optimize-blog-covers.mjs slug=chemin/image.png`. Le script conserve une source WebP de 1200 × 675 pour régénérer les exports sans dépendre du PNG hors dépôt. Pour les couvertures déjà importées, lancer `node scripts/optimize-blog-covers.mjs` sans argument.
3. Le script crée pour chaque sujet un WebP **640 × 360** et un JPEG OG **1200 × 630**, directement depuis la source haute résolution quand elle est disponible. Limites de contrôle : WebP ≤ 180 Ko, JPEG ≤ 300 Ko ; les fichiers actuels pèsent 4–18 Ko et 23–74 Ko. `python scripts/sync-blog-covers.py` affecte le WebP à toutes les traductions ; `python scripts/make-blog-contact-sheet.py` régénère cette planche.
4. Inspecter la planche, au moins une carte par catégorie à 390 px, les recadrages 16:9 et 1200:630, les contrastes et les métadonnées OG. Vérifier qu'un diagramme n'invente aucune capacité ou résultat client. Conserver les diagrammes MDX pertinents et ajouter des visuels de corps seulement quand ils clarifient le raisonnement.
5. Soumettre les faits, la formulation et les nouveaux visuels à revue humaine. Exécuter les tests ciblés, la suite complète, le build et les vérifications SEO avant toute publication.

## Vérification de cette série

- 20 sujets / 54 pages contrôlés par `node scripts/verify-blog-art.mjs` : format, dimensions, poids, champ `coverImage`, `og:image` et `twitter:image` corrects.
- Tests ciblés de contenu : 6/6 ; suite complète : 73/73 ; build Astro : 156 pages ; contrôles SEO existants : 21 pages OK.
- Revue navigateur locale : cartes EN en 1440 px et 390 px, diagramme EN/FR en 390 px, index ES en 390 px. Pas de débordement horizontal constaté sur ces vues. Les captures temporaires ne sont pas publiées ; la planche ci-dessus sert à la revue des 20 couvertures.
- L'unique erreur console observée en prévisualisation locale est l'échec DNS du beacon Cloudflare Insights externe. Aucun service externe supplémentaire n'a été ajouté.
