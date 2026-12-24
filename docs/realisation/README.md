# Réalisation : où en sont les 14 étapes

**Statut : état des lieux et propositions, à valider par Hicham, Omar et Nawfel.** Version 0.1, 23 décembre 2026.

> **Contradiction corrigée le 24 décembre 2026.** Les documents disaient que le développement n'avait pas commencé, alors qu'une application existe et tourne dans un autre dépôt, [medical-monitoring](https://github.com/Hicha-m/medical-monitoring). À la demande de Hicham, ils indiquent maintenant la phase de réalisation ; Omar et Nawfel doivent encore le confirmer. Ce dossier compare l'application aux consignes et ne contient aucun code.

## Documents

1. [Acteurs, cas d'utilisation, droits et règles métier](acteurs-cas-droits-regles.md)
2. [Exigences et traçabilité vers les tests](exigences-et-tracabilite.md)

## Avancement

« Fait » : les vérifications de l'étape ont été exécutées. « Partiel » : il manque ce qui est écrit à droite. Les chemins renvoient au dépôt medical-monitoring.

| Étape | État | Preuve | Ce qui manque |
|---|---|---|---|
| 1 Analyse fonctionnelle | proposée | les deux documents ci-dessus | validation par l'équipe ; TUT-07 à TUT-20 en grande partie ouverts |
| 2 Prototype d'interface | partiel | écrans réels, états dégradés vus dans `e2e/parcours.js` | pas d'écran d'affectation ni de liste d'état des moniteurs ; revue des trois membres |
| 3 Données | partiel | `docs/base-de-donnees.md`, sauvegarde restaurée et comparée | heures de réception et d'écriture ; migrations numérotées (le schéma est un script rejouable) ; rejeu de `data/reference-v1` |
| 4 Métier, réception, simulateurs | partiel | ADR 0028, tests de réception et du protocole | numéro de séquence, courbes physiologiques |
| 5 Centrale | partiel | parcours joué dans un vrai navigateur | supervision transversale, droits par service |
| 6 Recette | fait | `docs/recette.md` : DEV-01 à DEV-10 conformes, 3 défauts trouvés et corrigés | |
| 7 Persistance Docker | fait | `scripts/essai-exploitation.sh` : perte de la base puis restauration | migrations numérotées, comme à l'étape 3 |
| 8 Images | fait | versions fixes, utilisateur sans privilège | analyse de vulnérabilités des images |
| 9 Compose | fait | deux réseaux, matrice de connectivité conforme | |
| 10 Vérification | partiel | `docs/deploiement.md`, section 12 | recette DEV non rejouée dans les conteneurs |
| 11 Plan de mesure | fait | `docs/bancs/campagnes.md`, scripts versionnés | |
| 12 Étalonnage | partiel | deux passages par palier, écarts donnés | capacité propre de l'injecteur non mesurée |
| 13 Campagnes | partiel | MET-01 à 03, 06, 07, 08, 10 | MET-05 longue durée, MET-09, MET-11, MET-12 sous charge |
| 14 Analyse | partiel | premier composant limité identifié : l'écran, à 5 000 appareils | graphiques |
| CI/CD | partiel | tests et recherche de secrets sur chaque pull request ; essai Docker quand sa configuration change | branche `main` non protégée, analyse des dépendances, couverture, images publiées par version |

## Décisions attendues de l'équipe

1. Confirmer à trois que medical-monitoring est l'application du projet. La ligne de phase est à jour depuis le 24 décembre 2026.
2. Construire ou non un second service et la supervision transversale avant le 8 janvier 2027. C'est ce qui bloque F-11, F-16 et F-19. Hicham a choisi le 23 décembre de rester sur un seul service pour l'instant.
3. Service de référence : TUT-01 retient la réanimation adulte, l'application simule une unité de soins continus (USC).
4. Origine et validation des seuils (TUT-11).
5. Deux patients sur un lit : refuser la nouvelle admission (critère de F-02) ou clore l'ancien séjour (comportement au 23 décembre). Hicham a choisi le 24 décembre de refuser ; le changement est en cours dans l'application.

## Contexte pour une reprise autonome

**Rôle :** relier les consignes à ce qui est réellement fait et prouvé.
**À lire avant :** [consignes](../consignes/README.md) et [cahier de décisions](../analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md).
**Mise à jour :** à chaque étape terminée, avec un lien vers la preuve. Ne pas écrire « fait » sans vérification exécutée.
