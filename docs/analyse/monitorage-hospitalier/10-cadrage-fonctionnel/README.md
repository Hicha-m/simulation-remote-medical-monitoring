# Cadrage fonctionnel — services, parcours, appareils et tests

**Date de mise à jour :** 25 novembre 2026  
**Statut :** première baseline fonctionnelle enregistrée. La réanimation adulte polyvalente est le service initial ; la priorisation F-01 à F-22 est consignée dans le cahier de décisions. Les protocoles et seuils cliniques ne sont pas validés par un établissement partenaire.

Ce dossier transforme l'analyse hospitalière en scénarios compréhensibles et testables. Il ne constitue ni un protocole de soins, ni un cahier des charges clinique.

## Documents

1. [Comparer les services et choisir une référence](01-choix-service-reference.md)
2. [Parcours hospitaliers et personas](02-parcours-et-personas.md)
3. [Appareils et profils par service](03-appareils-et-profils-par-service.md)
4. [Contrats de données proposés](04-contrats-de-donnees.md)
5. [Workflows métier expliqués](05-workflows-metier.md)
6. [Points critiques, stratégie de test et acceptation](06-points-critiques-et-criteres-acceptation.md)
7. [Cartographie hospitalière et architecture du SI](07-cartographie-hospitaliere-et-architecture-du-si.md)
8. [Continuité électrique et fonctionnement dégradé](08-continuite-electrique-et-mode-degrade.md)
9. [Référence fonctionnelle V1 — benchmark de centrales et jeux de données](09-reference-fonctionnelle-benchmark.md) — comparaison GE/Dräger/Mindray, scénario multi-patients, données Barcelona/MIMIC et baseline candidate.

## Proposition de lecture

- Le service initial est désormais retenu : réanimation adulte polyvalente. La cible est multi-services avec centrales locales et supervision transversale.
- Lire les personas pour comprendre que le patient peut traverser plusieurs services et changer plusieurs fois d'appareils.
- Définir ensuite les appareils et les contrats logiques de données.
- Formaliser les workflows avant de choisir le découpage technique.
- Utiliser les points critiques comme base de la stratégie de test.
- Utiliser la référence fonctionnelle V1 comme point de départ documenté ; elle distingue capacités fabricants, données de recherche et propositions propres au projet.
- Utiliser la priorisation F-01 à F-22 du [cahier de décisions](../13-pilotage-projet/01-questionnaire-tuteur.md#2-fonctionnalités-attendues--comportements-du-système) comme baseline fonctionnelle provisoire ; les fonctionnalités souhaitées pourront être réduites selon la charge et les résultats des essais.

## Jeu de données de référence associé

Le [jeu de données de référence V1](../../../../data/reference-v1/README.md) fournit des fixtures reproductibles : MAP-01 MIMIC-IV, six moniteurs synthétiques affectés aux six lits actuels de la maquette, et un test de charge distinct à seize flux virtuels sans lits physiques. Il inclut aussi un inspecteur pour vérifier les pistes d'un échantillon Barcelona SICU.

## Dossier spatial associé

La maquette physique et la correspondance entre les parcours réels MIMIC-IV et les lits fictifs sont désormais dans [11 — Maquette de l'établissement](../11-maquette-etablissement/README.md).

## Principes de prudence

- Les personas sont fictifs et composites ; ils ne reproduisent pas un dossier réel.
- Les scénarios de démonstration doivent utiliser des données synthétiques ou des données publiques dé-identifiées autorisées, en conservant leur provenance.
- Les seuils, alarmes et conduites à tenir médicales ne sont pas validés ici et doivent provenir de sources documentées ou d'une validation professionnelle.
- Une fonction décrite par un fabricant n'est pas nécessairement déployée dans tous les hôpitaux.
- Le logiciel décrit ici ne doit pas être considéré comme un dispositif clinique validé ni être connecté à un patient réel sans autorisations et validations préalables.
## Contexte pour une reprise autonome

**Rôle :** relier les observations métier à des parcours, besoins, contrats logiques et critères d'acceptation candidats.  
**À lire :** [README du dossier hospitalier](../README.md), puis le workflow ou scénario visé.  
**Autorité :** la baseline de priorisation F-01 à F-22 est dans le [cahier de décisions](../13-pilotage-projet/01-questionnaire-tuteur.md). Les documents de ce dossier détaillent et testent les hypothèses ; ils ne changent pas seuls les priorités.  
**Limite :** les seuils cliniques et protocoles ne sont pas validés par un établissement partenaire.
