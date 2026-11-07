# LIGNE ÉDITORIALE — FullStackChris

## 0. Mise à jour positionnement (novembre 2026)

**Positionnement élargi :** Full-Stack Developer, AI-Assisted Development Specialist & Technical Trainer. L'angle formation (~7000h dispensées) et l'expérimentation réelle sur les coding agents (projet `agentic-workstation`) deviennent des piliers à part entière, pas une sous-catégorie de la section 6 ci-dessous.

**Données Search Console (août–nov. 2026, échantillon, à ne pas surinterpréter) :**
- Volume faible mais en croissance (+25% impressions, +7% clics sur 28j) ; `/blog/claude-code-workflows/` et la version ES de ce même article sont les meilleures pages organiques.
- Conséquence : prioriser le pilier AI & Coding Agents, continuer FR/EN/ES, renforcer le maillage interne entre articles et pages de prestations plutôt que multiplier les sujets.

**Quatre piliers actifs (remplace/complète la section 6) :**

| Pilier | Catégorie du blog | Statut |
|---|---|---|
| A. AI-Assisted & Agentic Development | `ai-agents` | Prioritaire |
| B. Full-Stack Engineering (TS/React/Node) | `web-development` | Actif |
| C. Real-World Projects & Case Studies | `projects-case-studies` | À nourrir (peu d'articles dédiés aujourd'hui) |
| D. Technical Training & Project Coaching | `training-tutorials` | Actif |

Ces catégories sont désormais un champ structuré (`category`) sur chaque article (schéma `src/content.config.ts`), avec filtrage client sur `/blog/`. Les anciens "Pillar 1–5" de la section 6 restent valables comme banque de sujets mais sont rattachés à l'une de ces 4 catégories plutôt qu'à une taxonomie séparée.

**Articles ajoutés (nov. 2026, EN d'abord, traduction FR/ES à suivre) :**
1. *From GitHub Issue to Pull Request: Orchestrating Autonomous AI Coding Agents* — `ai-agents` — angle cycle de vie opérationnel (admission → worktree → worker/runner → PR → recovery), distinct de l'article existant sur le setup d'environnement.
2. *AI Coding Agent Security: A Practical Hardening Checklist* — `ai-agents` — guide outil-agnostique en 6 catégories d'isolation, distinct de l'article existant sur l'incident OpenCode (qui reste la référence narrative, citée en cas d'étude).
3. *Migrating JavaScript to TypeScript: A Practical Guide with React* — `training-tutorials` — basé sur le dépôt public `cours-typescript-starter`.

Règle de non-duplication : avant de proposer un nouvel article sur les agents IA, vérifier d'abord s'il enrichit un article existant plutôt que d'en créer un nouveau sur un sujet déjà couvert.

---

## 1. Objectif du document

Ce document sert de référence éditoriale pour le Second Brain, les articles de blog, la newsletter, les posts LinkedIn/X, les carrousels, les scripts vidéo et les freebies du site `fullstackchris.dev`.

Le but est de garder une ligne cohérente :

> Aider des founders, freelances, développeurs et petites équipes à clarifier, construire et lancer des applications web avec React, Node.js, TypeScript et des workflows IA pratiques.

---

## 2. Positionnement central

### Phrase de positionnement

> Full-stack web development, AI workflows and technical coaching for builders.

### Promesse

> I help founders, freelancers and small teams clarify, build and launch web projects using React, Node.js, TypeScript and practical AI-assisted development workflows.

### Méthode centrale

**AI Clarity Framework**  
_Subtitle: The solo founder web app development method_

Étapes :

1. Idea — clarify the target user, idea and problem.
2. Scope — define the MVP, useful features and remove unnecessary complexity.
3. Design — naming, branding, design system and first product screens.
4. Stack — choose tools, technologies, hosting, database, AI and payment stack.
5. Workflow — set up the development and AI-assisted workflow.
6. Roadmap — plan phases and milestones.
7. Build — implement the first phase.
8. Autonomy — help the user continue independently.

---

## 3. Objectifs business

Les contenus doivent générer du trafic, mais surtout orienter vers les offres vendables.

### Services prioritaires

1. Full-stack development.
2. Web project coaching.
3. AI tools / AI-assisted development coaching.
4. AI Clarity Framework workshop.
5. MVP development / custom quote.
6. Newsletter gratuite, puis premium plus tard.

### Tunnel cible

```txt
Blog / LinkedIn / X / YouTube / Freebie
→ Newsletter signup
→ Trust building
→ Coaching 1h
→ Workshop
→ Development day
→ MVP/custom quote
```

---

## 4. Audience cible

### Audience principale

- Solo founders.
- Freelancers.
- Non-technical founders.
- Small teams.
- Junior/intermediate developers.
- Builders using AI tools.
- Startup profiles looking for practical execution.

### Problèmes fréquents de l’audience

- “I have an app idea but I don’t know where to start.”
- “AI generated code but I don’t understand it.”
- “My MVP scope is too big.”
- “I don’t know which stack to choose.”
- “I need a developer but I don’t know how to prepare.”
- “I want to build faster with AI but without creating a mess.”
- “I have screenshots/projects but don’t know how to present them professionally.”

---

## 5. Ton éditorial

### Ton général

- Clair.
- Pratique.
- Direct.
- Non-hype.
- Pédagogique.
- Opinionné mais humble.
- Orienté action.
- Professionnel sans être corporate.

### À éviter

- Buzzwords IA vides.
- Promesses irréalistes.
- “Build your SaaS in 24h” bullshit.
- Contenu générique généré par IA.
- Trop de théorie sans exemples.
- Trop de jargon sans explication.
- Trop de promotion directe.

### À privilégier

- Retours d’expérience.
- Exemples concrets.
- Checklists.
- Frameworks.
- Décisions techniques expliquées.
- Mistakes to avoid.
- “Here is what I would do.”
- Liens naturels vers services/freebies.

---

## 6. Piliers éditoriaux

## Pillar 1 — AI-Assisted Development

Objectif :
Attirer developers, freelancers, founders et profils intéressés par Claude Code, Cursor, Codex et les workflows IA.

Sujets :
- Claude Code workflows.
- Cursor / Codex comparisons.
- AI-generated code review.
- Prompting for real web projects.
- AI agents for development.
- How to avoid AI coding mess.
- Building with AI without losing control.

Exemples d’articles :
- How Solo Founders Can Use AI-Assisted Development Without Building a Mess
- How to Use Claude Code for Web Development
- How to Review AI-Generated Code Before Shipping
- Cursor vs Claude Code for Building Web Apps

CTA naturel :
- Web Project Coaching.
- AI Clarity Framework.
- Full-stack development session.

---

## Pillar 2 — MVP Clarity and Product Planning

Objectif :
Attirer founders, non-technical profiles et solo builders.

Sujets :
- MVP scope.
- Roadmap.
- Feature prioritization.
- Non-technical founder preparation.
- Cost of MVP.
- No-code vs low-code vs custom code.
- Product thinking before coding.

Exemples d’articles :
- From Web App Idea to MVP Roadmap: The AI Clarity Framework
- How to Define the First Version of Your MVP
- How to Cut Unnecessary Features Before Building
- MVP Planning Checklist for Solo Founders

CTA naturel :
- AI Clarity Framework workshop.
- Coaching.
- MVP custom quote.

---

## Pillar 3 — Full-Stack Web Development

Objectif :
Attirer clients qui ont besoin d’exécution concrète.

Sujets :
- React.
- TypeScript.
- Node.js.
- Astro.
- PostgreSQL.
- APIs.
- Dashboards.
- Refactoring.
- Bug fixing.
- Stack decisions.

Exemples d’articles :
- The React, TypeScript and Node.js Stack I Recommend for Web App MVPs
- How to Structure a Full-Stack Web App Project
- What a Full-Stack Developer Can Do in One Day
- How to Prepare Your Codebase Before Hiring a Developer

CTA naturel :
- Full-stack development.
- Development day.
- Custom MVP development.

---

## Pillar 4 — Design Systems and Landing Pages

Objectif :
Attirer founders et builders qui veulent rendre leurs apps plus crédibles.

Sujets :
- Design system tokens.
- Landing page structure.
- SaaS page design.
- Case study presentation.
- Product screenshots.
- UI components.
- Claude Design / design handoff.

Exemples d’articles :
- How to Create a Simple Design System for Your MVP
- How to Present Your Project as a Case Study
- How to Use AI Tools to Prototype a Landing Page
- Why Your MVP Needs a Landing Page Before More Features

CTA naturel :
- Design system freebie.
- Coaching.
- Full-stack implementation.

---

## Pillar 5 — Build Notes and Case Studies

Objectif :
Transformer les projets personnels en preuve commerciale.

Sujets :
- Keevo.
- Edumation.
- Singuessr.
- Railguessr.
- FreshWin.
- Architecture decisions.
- Product challenges.
- What the project proves.
- Technical mistakes and lessons.

Exemples d’articles :
- How I Built Keevo: A Local-First AI Video Workflow App
- Building Edumation: Scheduling Logic and Planning Automation
- What Singuessr Taught Me About Product Experiments
- Building Railguessr: Interactive Logic and User Experience

CTA naturel :
- Development session.
- Workshop.
- Custom project quote.

---

## 7. Réseaux prioritaires

| Canal | Priorité | Rôle | Formats | Fréquence | Horaires à tester | CTA principal |
|---|---:|---|---|---|---|---|
| Blog site | Très haute | SEO, LLM visibility, preuve longue durée | Articles 1200–2000 mots, case studies, guides | 1/semaine ou 2/mois | Publication matin ou début d’après-midi, peu critique | Services, freebies, newsletter |
| LinkedIn posts | Très haute | Audience B2B, crédibilité, réseau | Posts écrits, opinions, frameworks, build notes | 2–3/semaine | Mar–Ven, surtout 11h–17h ou 15h–18h Europe/Paris | Discussion, freebie, service |
| LinkedIn carrousels | Très haute | Engagement, pédagogie visuelle | PDF/document posts 6–12 slides | 1/semaine | Mer/Jeu/Ven, après-midi à tester | Freebie ou article |
| X / Twitter | Moyenne | Dev/AI niche, tests d’idées | Threads, mini tips, opinions | 3–5/semaine | Mar–Jeu matin, 8h–11h Europe/Paris | Article, freebie, newsletter |
| Newsletter beehiiv | Haute | Relation chaude, conversion douce | Monthly briefing | 1/mois | Mardi/mercredi matin à tester | Coaching/workshop/content |
| YouTube long-form | Moyenne plus tard | Autorité, confiance, evergreen | Tutorials, workflows, project breakdowns | 1/mois | Publication régulière, tester week-end/milieu semaine | Newsletter, coaching |
| Shorts/Reels | Moyenne | Découverte, recyclage rapide | 30–60s tips, mistakes, workflows | 1–2/semaine si facile | Tester midi/soir | Article ou newsletter |
| Medium | Faible/moyenne | Découverte secondaire | Repost article avec canonical si possible | 1–2/mois | Après publication sur site | Article original / newsletter |
| Reddit/Hacker News | Faible/moyenne | Trafic ponctuel très qualifié | Freebies utiles, templates open-source | Occasionnel | Quand ressource vraiment utile | GitHub/freebie/site |

Notes :
- Les horaires sont des points de départ, pas des vérités absolues.
- Tester pendant 4 à 8 semaines puis ajuster selon analytics réels.
- LinkedIn est prioritaire parce que la cible est B2B, founders, freelances, devs et recruteurs.

---

## 8. Planning éditorial hebdomadaire

### Version ambitieuse

```txt
Monday:
- Draft or publish blog article
- Extract 3 social angles

Tuesday:
- LinkedIn post opinion
- X mini thread

Wednesday:
- LinkedIn carousel
- Reply to comments

Thursday:
- LinkedIn practical post / build note
- Prepare newsletter snippet

Friday:
- Case study / personal learning post
- Review analytics and collect ideas
```

### Version réaliste

```txt
1 blog article per week OR 2 per month
2 LinkedIn posts per week
1 LinkedIn carousel per week
1 newsletter per month
1 freebie per month or every 6 weeks
1 case study improvement every 2 weeks
```

### Version minimum viable

```txt
2 strong articles per month
1 LinkedIn post per week
1 carousel every 2 weeks
1 newsletter per month
1 freebie every 2 months
```

---

## 9. Système de repurpose

Chaque contenu pilier doit produire plusieurs formats.

### Source principale

```txt
Blog article or case study
```

### Repurpose output

```txt
1. Newsletter summary
2. LinkedIn opinion post
3. LinkedIn carousel
4. X thread
5. Short video script
6. Freebie idea
7. Service page internal link
```

### Exemple

Article :
“How Solo Founders Can Use AI-Assisted Development Without Building a Mess”

Repurpose :
- LinkedIn post: “AI can help you build faster, but it can also help you create a mess faster.”
- Carousel: “7 mistakes solo founders make with AI coding tools”
- X thread: “How I would use Claude Code to scope an MVP”
- Newsletter: “Workflow of the month: AI-assisted scoping before coding”
- Freebie: “Claude Code MVP Prompt Pack”
- CTA: AI Clarity Framework workshop

---

## 10. Structure d’article blog

Chaque article doit inclure :

```md
# SEO Title

Short intro:
- who this is for
- what problem it solves
- what the reader will learn

## The Problem

Explain the real pain point.

## Why It Matters

Connect to business, product or development outcomes.

## The Framework / Approach

Give a clear method, checklist, decision tree or workflow.

## Practical Example

Use:
- a real project,
- a client-like scenario,
- Keevo / Edumation / Singuessr / Railguessr,
- or a realistic fictional example.

## Common Mistakes

List 3–7 mistakes to avoid.

## Recommended Tools

Mention tools only when relevant.

## Action Checklist

Give practical next steps.

## Related Service CTA

Example:
Need help applying this to your project? Book a 1-hour coaching session or explore the AI Clarity Framework workshop.

## FAQ

Add 3–5 questions.
```

Longueur recommandée :
- 1200–2000 mots pour articles piliers.
- 800–1200 mots pour articles tactiques.
- 2000+ mots seulement pour deep guides.

---

## 11. Structure LinkedIn post

### Format recommandé

```txt
Hook
→ Problem
→ Opinion / lesson
→ Concrete breakdown
→ Actionable takeaway
→ Soft CTA / question
```

### Exemple

```txt
AI can help you build faster.

But it can also help you create a mess faster.

The problem is not the tool.
The problem is asking AI to code before you have:

1. a clear scope
2. a stable data model
3. a realistic roadmap
4. a design direction
5. a definition of “done”

This is why I use the AI Clarity Framework before coding.

It turns an idea into:
→ MVP scope
→ stack decision
→ workflow
→ roadmap
→ first implementation phase

AI is much more useful when it has context.

What do you usually define before asking AI to build?
```

---

## 12. Structure carousel LinkedIn

### Format recommandé

6 à 12 slides.

```txt
Slide 1 — Strong title / promise
Slide 2 — The problem
Slide 3 — Why it happens
Slide 4 — Mistake / insight 1
Slide 5 — Mistake / insight 2
Slide 6 — Mistake / insight 3
Slide 7 — Framework / checklist
Slide 8 — Example
Slide 9 — Action steps
Slide 10 — CTA
```

### Règles

- 1 idée par slide.
- Très peu de texte.
- Gros titres.
- Contraste fort.
- Design cohérent.
- CTA doux : freebie, article, newsletter.
- Pas de lien externe obligatoire dans le post principal si tu veux tester la portée.
- Mettre éventuellement le lien en commentaire.

### Formats adaptés

- Frameworks.
- Checklists.
- Mistakes.
- Decision trees.
- Before/after.
- Project breakdowns.
- Tool workflows.

---

## 13. Structure newsletter

Newsletter gratuite :

**AI Clarity Notes**

Fréquence :
1 fois par mois.

Sections :

1. Useful AI Tool
2. Practical Dev Workflow
3. Resource to Read
4. MVP Advice
5. From My Workbench / Link to content or service

Ton :
- plus intime que le blog ;
- plus personnel ;
- plus curation + interprétation ;
- pas un dump de liens ;
- toujours une opinion.

CTA :
- book coaching ;
- read article ;
- download freebie ;
- explore AI Clarity Framework.

---

## 14. Structure script vidéo courte

Format 30–60 secondes.

```txt
Hook:
One sentence that creates tension.

Context:
Why this matters.

Point:
One clear idea.

Example:
Tiny example.

Action:
What to do next.

CTA:
Read the full article / download the checklist / follow for more.
```

Exemple :

```txt
Stop asking AI to build your whole MVP.

That is how you get a codebase you do not understand.

Before opening Claude Code or Cursor, define five things:
your user, the problem, the MVP scope, the stack and what “done” means.

AI is not a product manager.
It is an accelerator.

If your direction is messy, it will accelerate the mess.

I wrote a checklist for this: the AI Clarity Framework.
```

---

## 15. Freebies strategy

Freebies doivent servir à collecter des emails et qualifier l’audience.

### Freebies prioritaires

1. AI Clarity Framework Checklist.
2. Claude Code MVP Prompt Pack.
3. Astro SaaS Landing Page Starter.
4. Design System Starter Pack.
5. MVP Roadmap Template.
6. Guessr Game Template.
7. Admin Dashboard Starter.
8. Ecommerce Starter.
9. SaaS Boilerplate Lite.

### Chaque freebie doit inclure

- README.
- What it is.
- Who it is for.
- What is included.
- How to use it with AI tools.
- Installation/setup if code.
- Screenshots.
- Short demo video if possible.
- Suggested next steps.
- CTA toward a related service.

### CTA examples

```txt
Need help adapting this to your project?
Book a coaching session.

Want to turn your idea into a buildable roadmap?
Explore the AI Clarity Framework workshop.

Need implementation help?
Book a full-stack development day.
```

---

## 16. Second Brain workflow

Le Second Brain doit transformer la veille en contenu.

### Input

- YouTube videos.
- Articles.
- PDFs.
- Tool docs.
- Personal notes.
- Client/project learnings.
- Codebase notes.
- Design references.
- Newsletter ideas.

### Pipeline

```txt
Capture
→ Convert to Markdown
→ Summarize
→ Tag
→ Extract insights
→ Generate angles
→ Draft content
→ Human review
→ Publish
→ Repurpose
```

### Tags utiles

```txt
#ai-development
#claude-code
#cursor
#codex
#mvp
#solo-founder
#web-development
#react
#node
#typescript
#astro
#design-system
#landing-page
#case-study
#newsletter
#freebie
#linkedin
#youtube
```

---

## 17. Prompts internes pour le Second Brain

### Prompt — transformer une note en angles de contenu

```txt
Analyze this note and extract:
1. 3 possible blog article ideas
2. 3 LinkedIn post angles
3. 1 carousel outline
4. 1 newsletter section
5. 1 possible freebie
6. Related service CTA
7. Target audience
8. SEO keywords
```

### Prompt — transformer un article en social posts

```txt
Repurpose this article into:
1. A LinkedIn opinion post
2. A LinkedIn carousel outline with 8 slides
3. An X thread with 8 tweets
4. A 45-second video script
5. A newsletter summary
6. A CTA toward the most relevant service or freebie

Keep the tone practical, human, non-hype and based on real experience.
```

### Prompt — vérifier la qualité d’un article

```txt
Review this article for:
1. Clear target audience
2. Strong hook
3. Practical value
4. Original insight
5. SEO alignment
6. Internal links
7. Natural CTA
8. Avoiding generic AI writing
9. Missing examples
10. Potential repurposing opportunities
```

---

## 18. Mesure et optimisation

À suivre chaque semaine :

- article views ;
- source trafic ;
- LinkedIn impressions ;
- LinkedIn comments ;
- carousel saves/downloads ;
- newsletter signups ;
- freebie downloads ;
- service page visits ;
- contact clicks ;
- Stripe clicks ;
- bookings.

À améliorer selon données :

```txt
High impressions, low clicks:
→ improve CTA and link placement.

High page views, low conversion:
→ improve service offer, proof, pricing, FAQ.

High carousel engagement, low site traffic:
→ stronger freebie CTA.

High blog traffic, low signup:
→ add content upgrade / freebie.

High newsletter signup, no service inquiry:
→ add welcome sequence and clearer service bridge.
```

---

## 19. Règle finale

Chaque contenu doit répondre à au moins une de ces fonctions :

1. Attirer.
2. Éduquer.
3. Prouver.
4. Capturer un email.
5. Convertir vers un service.
6. Renforcer la marque personnelle.

Si un contenu ne fait aucune de ces choses, il n’est pas prioritaire.
