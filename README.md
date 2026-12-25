# Projet de monitorage hospitalier

Projet académique de conception d'un système logiciel de monitorage hospitalier multiparamétrique simulé.

## État du projet

- **Phase actuelle :** réalisation. L'application est développée depuis le 18 décembre 2026 dans un autre dépôt, [medical-monitoring](https://github.com/Hicha-m/medical-monitoring). Ce dépôt garde l'analyse, les décisions et les consignes. Où en est chaque étape : [Réalisation](docs/realisation/README.md).
- **Équipe :** Hicham, Omar et Nawfel.
- **Échéance de livraison :** 7 janvier 2027.
- **Contrainte confirmée :** la programmation réseau doit être réalisée en Java ; les autres technologies sont libres.

Le périmètre porte sur le monitorage hospitalier. La réanimation adulte polyvalente est le premier service retenu. La cible fonctionnelle envisagée comprend des centrales locales et une supervision transversale ; la version en cours couvre la réanimation adulte et l'USC avec une seule centrale. Plusieurs choix fonctionnels restent à arbitrer. Les décisions provisoires sont révisables.

## Commencer ici

1. [Instructions pour les agents](AGENTS.md) — ordre de lecture, autorité documentaire et règles de travail.
2. [Documentation du projet](docs/README.md) — carte générale des documents.
3. [Définition du produit](docs/produit.md) — synthèse de ce que nous définissons et questions ouvertes.
4. [Dossier de référence du monitorage hospitalier](docs/analyse/monitorage-hospitalier/README.md) — connaissance du domaine, équipements, métiers, besoins et sources.
5. [Pilotage et décisions](docs/analyse/monitorage-hospitalier/13-pilotage-projet/README.md) — état des décisions et historique des arbitrages.
6. [Consignes de réalisation](docs/consignes/README.md) — méthode des trois phases.
7. [Réalisation](docs/realisation/README.md) — état des 14 étapes et propositions à valider.
8. [Jeu de données de référence V1](data/reference-v1/README.md) — parcours MIMIC, fixtures synthétiques sur 6 lits et charge abstraite de 16 flux, provenance et outils de contrôle.

## Organisation documentaire

- **Connaissance du domaine :** `docs/analyse/monitorage-hospitalier/` conserve les recherches, faits documentés, sources et limites d'interprétation.
- **Définition du produit :** `docs/produit.md` synthétise problème, utilisateurs, périmètre, fonctionnement et décisions majeures. Les éléments ouverts y restent visibles.
- **Décisions de l'équipe :** `docs/analyse/monitorage-hospitalier/13-pilotage-projet/` conserve l'état courant et l'historique des arbitrages.
- **Recherche reproductible :** `docs/analyse/prompts/` conserve les prompts réutilisables ; un prompt n'est ni une preuve ni une décision.
- **Archives historiques :** `docs/historique/` conserve l'exploration initiale du 18 novembre 2026. Elle est hors du parcours de lecture courant et ne doit être consultée que pour retracer l'origine d'une réflexion.
- **Réalisation :** `docs/consignes/` décrit la méthode DEV → Docker → Metrics. L'avancement réel est suivi dans `docs/realisation/`.
- **Données de test :** `data/reference-v1/` contient un extrait MIMIC documenté et des fixtures synthétiques reproductibles ; ces dernières ne sont pas des données cliniques.

Chaque dossier possède un README local qui décrit son rôle, ses documents et le contexte à charger pour une reprise autonome. Lire le README du dossier ciblé avant d'explorer ses fichiers.

## Principes de travail

- Distinguer faits sourcés, observations, hypothèses, décisions provisoires et décisions vérifiées.
- Une suggestion d'agent ne devient jamais une décision sans validation explicite de l'équipe.
- En cas de contradiction, signaler le conflit plutôt que choisir arbitrairement.
- Ne pas inventer de seuils, de protocoles ou de conduites médicales.
- Préserver la provenance des sources et les conditions de réutilisation des jeux de données.
- Ne pas connecter la simulation à un patient, à un dispositif médical réel ou à un SIH de production sans autorisations et validations explicites.
