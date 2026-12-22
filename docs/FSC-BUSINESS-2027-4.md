# Validation de la Draft PR #5 — 22 décembre 2026

## Livré sur la branche

- Trois articles adaptés en EN et ES, avec les mêmes retours d'expérience vérifiables que les textes FR : Schedularrr, prototype de roulements anonymisé, Agentic Workstation, Keevo et formation IA. Slugs et visuels partagés entre langues.
- Maillage vers les articles associés, la page d'audit IA et la formation pertinente dans chaque langue. Canonicals, hreflang réciproques et sitemap contrôlés pour les 21 pages prioritaires.
- Offre express et périmètre validés par le propriétaire à 690 € HT. Mentions de validation tarifaire retirées du site ; autres prestations sur devis.
- `PUBLIC_TURNSTILE_SITE_KEY` transmis au build GitHub Actions de validation et de Pages depuis une variable de dépôt. La même variable doit être configurée séparément dans l'environnement de build Cloudflare. `EMAIL_FROM` désormais obligatoire pour l'API de contact.
- Routage et procédure de préproduction détaillés dans [CLOUDFLARE_DEPLOYMENT.md](../CLOUDFLARE_DEPLOYMENT.md).

## Résultats des contrôles

| Contrôle | Résultat |
| --- | --- |
| Tests ciblés contact et contenu | 11/11 passés avant la suite complète |
| Suite `pnpm test` | 73/73 passés |
| `pnpm run build` | 156 pages générées ; avertissements MDX/Browserslist préexistants |
| `scripts/verify-business-build.py` | 21 pages : canonical, hreflang, liens locaux, sitemap OK |
| `git diff --check` | OK |
| Secrets Worker (noms seulement) | Beehiiv présent ; Turnstile et Resend absents |
| Variable GitHub Actions `PUBLIC_TURNSTILE_SITE_KEY` | Absente (API 404) |
| HTTP public `/api/health` | 404 sur `fullstackchris.dev`, le domaine GitHub Pages et l'URL Worker documentée |
| Formulaire réel / email Resend | Non testé : configuration de préproduction manquante |

La configuration du widget Turnstile, le domaine d'envoi Resend et les variables de build Cloudflare n'étaient pas consultables en lecture seule. Aucun secret n'a été affiché ou ajouté au dépôt. Aucun déploiement, DNS ou fusion n'a été effectué pendant cette validation.

## Dernières opérations manuelles

1. Confirmer le Worker et son URL de préproduction réelle, puis obtenir un `/api/health` à 200 sans changer le DNS de production.
2. Créer/configurer un widget Turnstile pour ce hostname ; définir la clé publique au **build** Cloudflare et dans la variable GitHub Actions si ce pipeline doit rendre le formulaire ; définir la clé privée comme secret Worker de préproduction.
3. Vérifier le domaine expéditeur dans Resend ; configurer `RESEND_API_KEY`, `EMAIL_FROM`, `ADMIN_EMAIL` et le binding `CONTACT_RATE_LIMITER` dans l'environnement cible.
4. Tester sur préproduction les trois pages de diagnostic et un envoi isolé, puis les échecs Turnstile, le rate limit, la CSP, les redirections, les assets, le sitemap et le parcours newsletter. Vérifier la réception d'un seul email avec des données fictives.
5. Faire la revue humaine de la Draft PR et décider séparément de la publication et du routage DNS. Ne pas fusionner ni déployer à cette étape.
