# FSC-BUSINESS-2027-2 — revue de la Draft PR #5

État : branche de revue, aucun déploiement ni fusion. La publication des contenus et le tarif express attendent une validation humaine.

## Changements

- Espace réservé sous le header fixe dans `PageLayout` ; espacement du hero partagé ajusté. Diagnostic IA retiré des deux menus et ajouté comme carte au catalogue Services FR/EN/ES.
- Pages de diagnostic FR (URL conservée), EN et ES sur un composant commun. Quatre parcours distincts : express, audit approfondi, implémentation et formation. Le prix **690 € HT** est affiché comme **hypothèse**, pour un seul processus, 60 min de cadrage, examen d’exemples anonymisés et 45 min de restitution ; sans accès aux systèmes ni prototype.
- Schéma avant/après réutilisable avec règles, étape IA, validation, exceptions et export. Animation légère, désactivée avec `prefers-reduced-motion` ; présentation explicitement illustrative.
- Blog : couvertures SVG légères par catégorie, ratio 16:9 et dimensions fixées, titres et cartes harmonisés, filtres préservés. Texte du hero FR clarifié.
- SEO : titres/descriptions ciblés sur les pages indiquées par la baseline Search Console ; aucune URL modifiée ni volume de recherche inventé. Les trois articles FR et Claude Code Workflows FR intègrent les expériences transmises par le propriétaire. Le schéma pédagogique du pipeline sépare agent, contrôles déterministes et validation humaine.
- Formulaire : Turnstile validé côté Worker, contrôle du hostname, limitation via binding Cloudflare, réponse 429 et CSP étendue au seul domaine Turnstile. L’email, le honeypot, la validation des champs et le contrôle d’origine sont conservés.

## Baseline et décisions

Baseline fournie pour le 21/09–20/12/2026 : 6 321 impressions, 55 clics, CTR 0,87 %, position 22,1. Voir [rapport initial et complément](FSC-BUSINESS-2027-1.md) pour les priorités page par page, hypothèses tarifaires et étapes de configuration manuelle.

À valider : tarif express, périmètre et zone de prestation ; tarifs des autres offres ; descriptions des projets et des situations anonymisées ; textes FR avant toute traduction des **trois nouveaux articles**. Les pages de l’offre disposent déjà de versions EN/ES. Aucune métrique de performance ou résultat client n’a été ajouté.

## Vérification

- Tests ciblés contact et contenu : 11/11. Suite complète : **73/73**. Les tests isolés simulent jeton absent, invalide ou expiré, erreur réseau, limite de fréquence et envoi d’email échappé.
- Build Astro : **150 pages**. Les trois pages d’offre et trois articles FR contrôlés dans le sitemap, avec canonical, hreflang adapté et JSON-LD ; leurs liens internes pointent vers des routes générées.
- `wrangler deploy --dry-run` réussi : bundle Worker valide, binding `CONTACT_RATE_LIMITER` reconnu à 5 requêtes par 60 secondes. Aucune publication effectuée.
- Revue navigateur : diagnostic FR desktop 1280 px et mobile 390 px, blog FR mobile et desktop. Aucun chevauchement visible sous le header ; pas de débordement horizontal constaté sur le blog mobile. Le beacon Cloudflare a échoué à charger sur localhost, sans bloquer la page.
- Formulaire côté navigateur désactivé dans le build local sans clé publique Turnstile ; aucun email réel envoyé. Le forfait Cloudflare et le binding en environnement cible restent à confirmer avant publication. Le rate limiting Workers est approximatif par point de présence.

## Captures

| Vue | Avant publié | Après local |
| --- | --- | --- |
| Cartes blog mobile | [Avant](FSC-BUSINESS-2027-2-captures/before-blog-mobile.png) | [Après](FSC-BUSINESS-2027-2-captures/after-blog-cards-mobile.png) |
| Diagnostic desktop | — page absente du site publié | [Après](FSC-BUSINESS-2027-2-captures/after-diagnostic-desktop.png) |
| Diagnostic mobile | — page absente du site publié | [Après](FSC-BUSINESS-2027-2-captures/after-diagnostic-mobile.png) |
| Blog desktop | — | [Après](FSC-BUSINESS-2027-2-captures/after-blog-desktop.png) |
