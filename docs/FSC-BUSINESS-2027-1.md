# FSC-BUSINESS-2027-1 — audit et plan commercial

État : préparation sur branche dédiée, validation éditoriale et commerciale requise avant publication. Audit du dépôt au 22 décembre 2026 ; aucun accès confirmé à Search Console ni au tableau de bord Cloudflare.

## Audit de l’existant

| Sujet | Constat vérifié dans le dépôt | Action |
| --- | --- | --- |
| Architecture | Astro statique, React islands, Worker pour les API ; contenu réparti entre `src/config`, `src/components/pages/content` et blog MDX. | Réutiliser les composants et routes existants. |
| Formations | Trois parcours détaillés en FR, EN et ES : React/TypeScript, Node/backend, IA pour développeurs. CTA vers Calendly. | Relier la formation IA au diagnostic ; ne pas présenter cette formation technique comme un cours métier générique. |
| Blog | 14 articles FR, 16 EN, 14 ES avant cette mission ; sujets dominants : développement assisté par IA, agents de code, MVP, sécurité. Plusieurs déclinaisons sont localisées. | Ajouter un groupe FR sur l’automatisation métier, absent des titres existants. Ne créer des traductions qu’après revue. |
| Positionnement | Accueil/services ciblent surtout développeurs, fondateurs et MVP ; la cible PME opérationnelle est peu visible. | Offrir une entrée claire par le processus métier et ses contraintes. |
| Conversion | Contact : Calendly intégré, sans formulaire qualifiant général. Newsletter et parcours shop/booking distincts ; shop/booking sous flag. | Formulaire dédié au diagnostic et appel existant en repli. Aucun changement de newsletter. |
| SEO | Canonical, hreflang, OG, JSON-LD, sitemap Astro, redirections Worker et métadonnées MDX en place. Articles FR seuls ont déjà des liens de langue limités aux versions disponibles. | Page FR seule avec `availableLocales={['fr']}` ; vérifier sitemap et URLs après build. |
| Performance | Astro statique et images optimisées, mais Calendly charge ses ressources sur contact. Aucun rapport Core Web Vitals du site consulté. | Mesurer LCP/INP/CLS sur mobile avant optimisation. |
| Mesure | Cloudflare Web Analytics conditionné à un token ; `trackEvent` tente des événements personnalisés, dont le support dépend du forfait. Aucun tableau de bord ou export accessible ici. | Suivre les demandes confirmées côté réception, puis raccorder des événements de conversion à un outil effectivement disponible. |
| Projets | Keevo documente un pipeline web fonctionnel ; packaging desktop et inférence embarquée non finalisés. Agentic Workstation, Schedularrr et le prototype de roulements ne sont pas documentés dans ce dépôt. | Les citer seulement après preuves et accord du propriétaire. Ne pas reprendre comme résultats validés les chiffres non sourcés d’autres fiches projet. |

### Données nécessaires pour compléter l’audit

- Export Search Console sur 12 à 16 mois : pages, requêtes, pays, appareils, clics, impressions, CTR, position ; couverture/indexation et Core Web Vitals. Comparer les périodes à saisonnalité équivalente.
- Accès en lecture ou exports Cloudflare Web Analytics : pages d’entrée, referrers, appareils, tendances ; confirmer la présence du token de production.
- Nombre de demandes réellement reçues, qualifiées, converties en devis et en missions, par source ; sans données personnelles dans l’export.
- Parcours mobile et accessibilité : revue manuelle clavier/lecteur d’écran, puis mesure Lighthouse sur production et aperçu.

## Priorités

**P0 avant publication** — offre, prix express et textes FR validés le 22 décembre 2026 ; vérifier les faits projet, la configuration `RESEND_API_KEY`, `EMAIL_FROM`, `ADMIN_EMAIL` et la livraison réelle d’un email test ; contrôler la confidentialité du formulaire et la protection anti spam. Vérifier les liens et la navigation mobile. Aucune publication automatique.

**P1 dans le premier mois** — ajouter un lien contextuel depuis la formation IA et les pages services FR ; connecter la mesure des soumissions confirmées à un outil disponible ; importer les exports GSC et Web Analytics ; revoir les pages d’entrée à forte intention.

**P2 après signal** — publier les traductions utiles, optimiser les pages selon requêtes et conversions réelles, produire des supports pédagogiques courts.

## Offre et prix

Le propriétaire a validé le diagnostic express à **690 € HT**, son périmètre et ses livrables le 22 décembre 2026. Les autres prestations restent sur devis ; leurs montants éventuels dans le tableau ci-dessous demeurent des estimations internes.

| Prestation | Périmètre | Livrable | Prix HT / estimation interne |
| --- | --- | --- | --- |
| Diagnostic IA | 1 processus, 2 à 4 entretiens, échantillon de dossiers, analyse des risques et restitution ; 2 à 3 jours de travail | Carte du processus, 3 à 5 pistes classées, prérequis, feuille de route | 1 500 à 2 400 € |
| Implémentation pilote | 1 cas retenu, données autorisées, prototype et tests, 5 à 10 jours selon intégrations | Prototype démontrable, journal d’essais, documentation, décision de suite | 3 500 à 8 000 € sur devis |
| Formation | Groupe et objectifs définis après positionnement ; 1 à 2 jours | Programme, exercices, supports, évaluation | 900 à 1 600 € / jour sur devis |

Exclusions à chiffrer séparément : licence/API, migration de données, déploiement en production, maintenance, déplacements. Un diagnostic peut conclure à une simplification sans IA. Les critères de réussite sont choisis avant chaque pilote ; aucune économie n’est promise sans mesure.

## Maillage et parcours

| Point d’entrée | Lien principal | Lien complémentaire |
| --- | --- | --- |
| Page diagnostic | Formulaire qualifiant puis contact Calendly | Trois articles, formation IA, Keevo |
| Article « processus » | Diagnostic | Article « prototype », formation IA |
| Article « prototype » | Diagnostic | Article « processus », formation IA, Keevo |
| Article « choisir » | Diagnostic | Deux autres articles, formation IA, Keevo |
| Formation IA FR | Demande de programme/devis existante | Diagnostic pour besoin métier en amont |

Les URLs et intitulés sont portés par les contenus. Les nouvelles pages FR ne doivent pas émettre de `hreflang` EN/ES vers des pages inexistantes.

## Mesure de conversion

Événement cible : formulaire accepté **après** réponse 200 de `/api/contact/diagnostic`, avec provenance de page et catégorie de besoin, sans contenu de message ni adresse email dans l’analytique. Suivre séparément clic Calendly et rendez-vous réellement pris ; un clic ne prouve pas une réservation. Le Worker envoie aujourd’hui un email via Resend, sans stockage en D1 ni compteur. La mesure exacte exige soit un export fiable des emails reçus, soit un mécanisme d’événements serveur/CRM validé. Ne pas présenter `trackEvent` comme une mesure de conversion confirmée tant que le forfait Cloudflare et le tableau de bord ne sont pas vérifiés.

## Calendrier éditorial — huit semaines après validation

| Semaine | Sujet central | Intention | Réemploi pédagogique |
| --- | --- | --- | --- |
| 1 | Comment une requête web traverse navigateur, DNS, HTTP et serveur | Fondamental web, recherche pédagogique | Schéma animé du trajet, vidéo 60 s |
| 2 | Données, règles et exceptions : décrire un processus avant de coder | Fondamental informatique, acquisition PME | Fiche de cours et diagramme de flux |
| 3 | Quels processus automatiser avec l’IA dans une PME ? | Découverte du diagnostic | Grille de tri imprimable, vidéo courte |
| 4 | Pourquoi une intégration simple peut suffire sans IA | Contrepoint pratique, qualité de décision | Comparatif animé règles/IA |
| 5 | Automatiser un workflow métier avec l’IA : cadrer un prototype utile | Intention de mise en œuvre | Schéma de pipeline, exercice en cours |
| 6 | Retour technique Keevo : étapes, contrôle et limites actuelles | Preuve d’expertise documentée | Démo annotée après accord, diagramme |
| 7 | Formation IA, automatisation ou outil sur mesure : par quoi commencer ? | Comparaison d’offres | Arbre de décision, vidéo courte |
| 8 | Tester un flux assisté par IA : échantillon, erreurs et reprise humaine | Qualité opérationnelle | Checklist, exercice de revue |

Les trois articles de cette mission correspondent aux semaines 3, 5 et 7. Le reste est un calendrier proposé, sans texte rédigé. L’ordre peut changer après lecture des requêtes Search Console.

## Validations humaines requises

1. Confirmer cible prioritaire, intitulé « Diagnostic IA », zone géographique, capacité de livraison, prix, conditions et délais.
2. Vérifier toutes les descriptions de Keevo utilisées ; obtenir des preuves avant toute mention de Agentic Workstation, Schedularrr, prototype de roulements ou cas client. Aucun témoignage ni résultat client n’a été ajouté.
3. Préciser une expérience réelle de terrain si un passage à la première personne est souhaité. Les nouveaux articles évitent les anecdotes à la première personne.
4. Valider le destinataire du formulaire, la durée de conservation des emails et la notice de confidentialité avec le propriétaire.
5. Valider les textes FR, puis décider si et quand traduire EN/ES et publier les contenus.

## Vérifications techniques

Sur la branche : 23 tests ciblés réussis, puis 71 tests sur 71 réussis. `pnpm run build` réussi : 148 pages générées. Les quatre nouvelles URLs FR figurent dans `sitemap-0.xml` ; chacune possède canonical, `hreflang` FR et x-default, et JSON-LD. Les liens internes pointent vers des routes générées. La page utilise une grille adaptative et des champs étiquetés, mais aucune revue visuelle mobile ni test lecteur d’écran n’a été réalisé. `astro check` demande d’installer `@astrojs/check` et `typescript` ; aucune dépendance n’a été ajoutée pour cette vérification facultative. L’email et les conversions n’ont pas été testés sur la production. Ne pas confondre build réussi et validation des conversions en production.

## Complément FSC-BUSINESS-2027-2

Baseline Search Console fournie par le propriétaire, période du 21/09 au 20/12/2026 : **6 321 impressions, 55 clics, CTR 0,87 %, position moyenne 22,1**. Ce sont des agrégats ; aucune hausse de trafic ne peut être attribuée aux modifications avant une comparaison ultérieure.

| Priorité | Donnée fournie | Action |
| --- | --- | --- |
| Coaching technique FR | 127 impressions, 7 clics | Titre plus précis sur l’aide React/Node ; URL conservée. |
| IA locale/Tauri EN | 603 impressions, position 10,74 | Titre aligné sur l’état réel de Keevo : local-first, inférence embarquée encore en projet. |
| Claude Code Workflows ES | 301 impressions, 0 clic | Titre et description plus explicites, sans changement d’URL. |
| Claude Code Workflows EN/FR | Pages prioritaires, métriques non fournies | Titres plus concrets ; expérience Agentic Workstation intégrée en FR après entretien. |
| Développement MVP EN | 969 impressions | Titre et description plus précis sur le cadrage et la livraison. |
| Formation Claude Code/Codex | Offre de formation développeurs existante | Conserver une promesse proportionnée au programme publié ; revoir l’évolution après données par requête. |

Les quatre couvertures SVG sont des visuels éditoriaux légers par catégorie ; elles évitent les décalages de page grâce aux dimensions 640 × 360 et au ratio fixe. Les articles FR utilisent désormais les faits transmis par le propriétaire : Schedularrr, prototype de roulements anonymisé, Agentic Workstation et Keevo. La maturité exacte des projets hors Keevo reste à corroborer avant publication. Les articles EN/ES de ce trio restent en attente de validation FR.

### Configuration manuelle de la prise de contact

1. Créer un widget Turnstile pour `fullstackchris.dev` et des widgets distincts pour les environnements de test ; renseigner `PUBLIC_TURNSTILE_SITE_KEY` au build et `TURNSTILE_SECRET_KEY` comme secret Worker. Ne jamais exposer la clé secrète.
2. Vérifier `RESEND_API_KEY`, `EMAIL_FROM` et `ADMIN_EMAIL` dans l’environnement cible ; effectuer un envoi isolé avant toute publication.
3. Le binding `CONTACT_RATE_LIMITER` dans `wrangler.jsonc` prévoit cinq requêtes par IP et par minute. La limite est approximative et locale au point de présence Cloudflare. Confirmer dans le compte Cloudflare que cette API est disponible avec le forfait actif, puis tester le statut 429. Une règle WAF sur `/api/contact/diagnostic` peut compléter la protection si le domaine est proxifié et qu’un emplacement est libre dans le forfait.
4. Le formulaire reste désactivé si la clé publique n’est pas présente au build. Le serveur refuse l’envoi si le secret, le binding ou l’email manquent. La CSP n’autorise Turnstile que sur `challenges.cloudflare.com`.

Références : [validation Turnstile](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/), [binding Rate Limiting Workers](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/), [limites WAF par forfait](https://developers.cloudflare.com/waf/rate-limiting-rules/).

**Décisions commerciales ouvertes** : définir, au cas par cas, le territoire, les déplacements et les éventuels frais ; chiffrer l’audit approfondi, l’implémentation et la formation sur devis. L’express validé comprend un processus, 60 min de cadrage, l’examen d’exemples anonymisés et 45 min de restitution ; aucun accès aux systèmes ni prototype.
