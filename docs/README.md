# Documentation du projet

Ce dossier distingue les connaissances sur le domaine, la définition du produit, les décisions de l'équipe, la méthode de réalisation et les archives historiques.

## Parcours de lecture courant

1. **Comprendre le produit :** [Définition du produit](produit.md). Synthèse en construction ; les questions ouvertes y restent visibles.
2. **Comprendre le domaine hospitalier :** [Dossier de référence — monitorage hospitalier](analyse/monitorage-hospitalier/README.md).
3. **Retrouver les décisions et leur historique :** [Pilotage du projet](analyse/monitorage-hospitalier/13-pilotage-projet/README.md).
4. **Préparer une recherche ciblée :** [Prompts de recherche](analyse/prompts/README.md). À consulter lorsqu'une nouvelle recherche doit être menée.
5. **Comprendre la méthode de réalisation prévue :** [Consignes DEV → Docker → Metrics](consignes/README.md).
6. **Voir où en sont les étapes :** [Réalisation](realisation/README.md). État des lieux et propositions, à valider par l'équipe.

## Rôle et autorité des documents

| Document | Rôle | Ne remplace pas |
|---|---|---|
| [produit.md](produit.md) | Synthèse du problème, des utilisateurs, du périmètre, du fonctionnement et des décisions produit. | Les preuves et le journal détaillé des décisions. |
| [analyse/monitorage-hospitalier/](analyse/monitorage-hospitalier/README.md) | Référence courante de connaissance du domaine et des systèmes hospitaliers. | La définition du produit ou les décisions de l'équipe. |
| [analyse/monitorage-hospitalier/13-pilotage-projet/](analyse/monitorage-hospitalier/13-pilotage-projet/README.md) | État courant des questions, décisions et arbitrages. | Les sources métier, médicales ou réglementaires. |
| [analyse/prompts/](analyse/prompts/README.md) | Consignes réutilisables pour conduire des recherches ciblées. | Une preuve, une exigence ou une décision. |
| [consignes/](consignes/README.md) | Méthode des phases de réalisation. | L'avancement réel, suivi dans `realisation/`. |
| [realisation/](realisation/README.md) | État des 14 étapes, exigences proposées et preuves. | Une décision de l'équipe ou un changement de phase. |
| [historique/](historique/README.md) | Accès ponctuel aux documents historiques conservés. | L'état actuel du produit, du domaine ou des décisions. |

## Règles de lecture

1. Lire le README du dossier avant d'ouvrir ses documents.
2. Pour une tâche courante, partir de la référence du monitorage hospitalier et des documents ciblés ; ne pas parcourir les archives par défaut.
3. Ne charger que les documents utiles à la tâche ; remonter vers les dossiers parents si nécessaire.
4. Distinguer faits sourcés, déductions, hypothèses et décisions.
5. En cas de divergence, vérifier la date et le statut, puis signaler le conflit.
6. Les décisions officielles restent celles explicitement validées et consignées par l'équipe.

## Phase actuelle

Le projet est en **phase de réalisation**. L'application est dans un autre dépôt, [medical-monitoring](https://github.com/Hicha-m/medical-monitoring) ; elle a déjà fait l'objet d'étapes DEV, Docker et Metrics. Ce qui est fait, partiel ou absent est dans [Réalisation](realisation/README.md). La définition du produit garde des questions ouvertes, et elles restent visibles.
