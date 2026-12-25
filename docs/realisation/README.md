# Réalisation : où en sont les 14 étapes

**Statut : état des lieux et propositions, à valider par Hicham, Omar et Nawfel.** Version 0.2, 25 décembre 2026 (medical-monitoring, commit `1bfafad`).

> **Contradiction corrigée le 24 décembre 2026.** Les documents disaient que le développement n'avait pas commencé, alors qu'une application existe et tourne dans un autre dépôt, [medical-monitoring](https://github.com/Hicha-m/medical-monitoring). À la demande de Hicham, ils indiquent maintenant la phase de réalisation ; Omar et Nawfel doivent encore le confirmer. Ce dossier compare l'application aux consignes et ne contient aucun code.

## Documents

1. [Acteurs, cas d'utilisation, droits et règles métier](acteurs-cas-droits-regles.md)
2. [Exigences et traçabilité vers les tests](exigences-et-tracabilite.md)

## Avancement

« Fait » : les vérifications de l'étape ont été exécutées. « Partiel » : il manque ce qui est écrit à droite. Les chemins renvoient au dépôt medical-monitoring.

| Étape | État | Preuve | Ce qui manque |
|---|---|---|---|
| 1 Analyse fonctionnelle | proposée | les deux documents ci-dessus | validation par l'équipe ; TUT-07 à TUT-20 en grande partie ouverts |
| 2 Prototype d'interface | partiel | écrans réels, états dégradés vus dans `e2e/parcours.js` | pas d'écran d'affectation ; revue des trois membres |
| 3 Données | partiel | `docs/base-de-donnees.md`, sauvegarde restaurée et comparée, migrations numérotées (ADR 0034), rejeu de `data/reference-v1` (`RejeuReferenceTest`) | heures de réception et d'écriture |
| 4 Métier, réception, simulateurs | fait | ADR 0028, numéro de séquence (ADR 0032), courbes ECG et pouls (ADR 0035), deux services (ADR 0037) | |
| 5 Centrale | partiel | parcours joué dans un vrai navigateur | supervision transversale, droits par service |
| 6 Recette | fait | `docs/recette.md` : DEV-01 à DEV-10 conformes, 3 défauts trouvés et corrigés | |
| 7 Persistance Docker | fait | `scripts/essai-exploitation.sh` : perte de la base puis restauration ; `MigrationsTest` | |
| 8 Images | fait | versions fixes, utilisateur sans privilège, failles connues relevées chaque lundi (`docs/qualite.md`) | |
| 9 Compose | fait | deux réseaux, matrice de connectivité conforme | |
| 10 Vérification | partiel | `docs/deploiement.md`, section 12 | recette DEV non rejouée dans les conteneurs |
| 11 Plan de mesure | fait | `docs/bancs/campagnes.md`, scripts versionnés | |
| 12 Étalonnage | partiel | deux passages par palier, écarts donnés | capacité propre de l'injecteur non mesurée |
| 13 Campagnes | partiel | MET-01 à 03, 06 à 10 | MET-05 longue durée et MET-12 sous charge (essai de 24 h en cours), MET-11 (une seule centrale) |
| 14 Analyse | partiel | premier composant limité identifié : l'écran, à 5 000 appareils | graphiques |
| CI/CD | partiel | tests et recherche de secrets sur chaque pull request ; essai Docker quand sa configuration change | couverture et failles rapportées, sans bloquer ; branche `main` non protégée ; images non publiées par version |

## Décisions attendues de l'équipe

1. Confirmer à trois que medical-monitoring est l'application du projet. La ligne de phase est à jour depuis le 24 décembre 2026.
2. Second service : **tranché** par Hicham le 24 décembre 2026. L'application simule la réanimation adulte et l'USC, suivies par une seule centrale, avec un vrai transfert de l'une à l'autre ([PR 35](https://github.com/Hicha-m/medical-monitoring/pull/35)). La supervision transversale et les droits par service ne sont pas prévus avant le 7 janvier 2027 : F-11 et F-19 restent partielles.
3. Service de référence : **réglé**. La réanimation adulte (TUT-01) est simulée ; l'USC s'y ajoute.
4. Origine et validation des seuils (TUT-11).
5. Deux patients sur un lit : **tranché** par Hicham le 24 décembre 2026, la deuxième admission est refusée (critère de F-02, [PR 33](https://github.com/Hicha-m/medical-monitoring/pull/33)).

## Contexte pour une reprise autonome

**Rôle :** relier les consignes à ce qui est réellement fait et prouvé.
**À lire avant :** [consignes](../consignes/README.md) et [cahier de décisions](../analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md).
**Mise à jour :** à chaque étape terminée, avec un lien vers la preuve. Ne pas écrire « fait » sans vérification exécutée.
