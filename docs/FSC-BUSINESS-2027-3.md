# FSC-BUSINESS-2027-3 — revue visuelle et commerciale

## Changements

- Services : le rail et la grille utilisent `--ladder-count` dérivé des quatre étapes réellement affichées. Numéros 01–04 et icônes conservées. L'offre **Audit IA & automatisation** est maintenant rendue par la même boucle que les autres services, placée en premier et marquée « IA & automatisation ». Les intitulés EN/ES et métadonnées ont été adaptés. Aucun lien dédié dans la navigation.
- Diagnostic : hero à deux colonnes, comparaison avant/après, étapes règles / IA / contrôle humain / export, issue d'exception et mouvement limité aux connecteurs. Les quatre prestations sont comparables ; l'express est mis en avant. Exemples métier, déroulement, aperçu de livrables et contenus associés ont été ajoutés. Les exemples sont pédagogiques, sans résultats clients revendiqués.
- Blog : six SVG de 640 × 360 px, sans texte localisé, entre 1,5 et 2,9 Ko. `coverImage` sert aux trois nouveaux articles FR, aux trois versions de Claude Code Workflows, à l'article Tauri EN et aux trois versions du coût d'un MVP. Les couvertures de catégorie restent le fallback. `alt=""` est intentionnel : l'image est décorative et le titre adjacent nomme déjà l'article.
- Articles FR : composant Astro réutilisable `EditorialDiagram` pour workflow avant/après, contrôles déterministes, pipeline multi-agents et arbre de décision. Les URLs restent identiques. Les traductions des trois nouveaux articles attendent encore la validation éditoriale FR prévue dans FSC-BUSINESS-2027-2.
- Liens : teinte calme et soulignement maintenu dans le corps éditorial ; CTA et cartes pour les liens commerciaux. Focus visible et marges d'ancre adaptées au header fixe.

## Workflow Content Factory

1. Choisir le problème traité et dessiner un schéma sans résultat ou chiffre non vérifié. Réutiliser `src/components/diagrams/EditorialDiagram.astro` pour les quatre formes prévues ; ajouter une variante seulement si la structure du raisonnement change.
2. Créer une miniature dans `scripts/generate-editorial-covers.py`, puis lancer `python scripts/generate-editorial-covers.py`. Le SVG doit rester 640 × 360, sans texte localisé ni données client. Vérifier son poids et l'affichage sur fonds clair/sombre si le design évolue.
3. Renseigner `coverImage` dans le frontmatter MDX. Réutiliser le même asset entre traductions lorsque le schéma ne contient pas de texte. Conserver le fallback de catégorie pour les articles sans visuel propre.
4. Placer l'illustration près de l'explication qu'elle clarifie, avec une légende qui distingue schéma pédagogique et fait observé. Vérifier la lisibilité à 390 px, les contrastes et l'absence de débordement.
5. Faire valider les faits, la formulation à la première personne, les prix et les traductions par le propriétaire. Lancer tests, build et `python scripts/verify-business-build.py` avant revue Draft PR. Aucune publication automatique.

## Contrôle visuel

Avant : [Diagnostic desktop](FSC-BUSINESS-2027-2-captures/after-diagnostic-desktop.png), [Diagnostic mobile](FSC-BUSINESS-2027-2-captures/after-diagnostic-mobile.png), [Blog desktop](FSC-BUSINESS-2027-2-captures/after-blog-desktop.png), [Blog mobile](FSC-BUSINESS-2027-2-captures/after-blog-cards-mobile.png). Aucune capture Services de la révision précédente n'était disponible.

Après : [Diagnostic desktop](FSC-BUSINESS-2027-3-captures/diagnostic-fr-desktop.png), [Diagnostic mobile](FSC-BUSINESS-2027-3-captures/diagnostic-fr-mobile.png), [workflow mobile](FSC-BUSINESS-2027-3-captures/diagnostic-fr-workflow-mobile.png), [prestations](FSC-BUSINESS-2027-3-captures/diagnostic-fr-offers.png), [Services](FSC-BUSINESS-2027-3-captures/services-fr-desktop.png), [rail](FSC-BUSINESS-2027-3-captures/services-fr-ladder.png), [catalogue](FSC-BUSINESS-2027-3-captures/services-fr-catalogue.png), [Services mobile](FSC-BUSINESS-2027-3-captures/services-fr-mobile.png), [Blog desktop](FSC-BUSINESS-2027-3-captures/blog-fr-desktop.png), [Blog mobile](FSC-BUSINESS-2027-3-captures/blog-fr-mobile.png), [schéma MDX mobile](FSC-BUSINESS-2027-3-captures/article-diagram-mobile.png).

Le contrôle mobile a détecté un débordement prix/CTA sur la carte IA ; corrigé puis recapturé. Les neuf pages Services, Diagnostic et Blog FR/EN/ES ont été ouvertes à 390 px : aucun débordement horizontal. Filtre Blog FR : 17 cartes avant, 10 après choix « IA et agents », `aria-pressed=true`. Le seul échec console restant en prévisualisation locale est le chargement du beacon Cloudflare Insights externe, sans incidence sur le rendu local.
Le connecteur animé passe de `flow-pulse` à `none` quand `prefers-reduced-motion: reduce` est activé. Un CTA « Implémentation » présélectionne bien ce besoin dans le formulaire.

## Validation technique

- Tests ciblés `site-content` et `contact` : passés avant la suite complète ; Turnstile et limitation de fréquence restent couverts par les tests de contact existants.
- Suite `pnpm test` : passée.
- `pnpm run build` : 150 pages.
- `python scripts/verify-business-build.py` : 15 pages ciblées, canonicals, cibles hreflang, liens locaux et sitemap vérifiés.
- `astro check` n'a pas été lancé : `@astrojs/check` est absent et la commande demande son installation. Le build Astro passe sans cette dépendance.
- La PR reste en Draft. Le workflow `validate.yml` s'exécute sur PR vers `main` ; `static.yml` ne déploie que sur push `main` ou déclenchement manuel.

## Validation humaine restante

- L'intitulé de l'offre, le tarif express de 690 € HT, le périmètre et les livrables ont été validés par le propriétaire le 22 décembre 2026.
- Valider le texte FR et la formulation des exemples avant adaptation des trois nouveaux articles en EN/ES.
- Confirmer la configuration Turnstile et le comportement du formulaire sur l'environnement Cloudflare réel avant toute publication.
