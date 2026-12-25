# Définition du produit

**Statut :** document de synthèse en construction — phase de réalisation.  
**Mis à jour :** 24 décembre 2026 (phase et section 7 ; le reste date du 4 décembre).

Ce document doit permettre à l'équipe, au tuteur et à un agent qui reprend le dépôt de comprendre rapidement le produit que nous cherchons à définir. Il ne remplace ni les recherches métier, ni le cahier de décisions, ni les sources.

> Ce qui n'a pas encore été formulé ou validé par l'équipe reste indiqué comme ouvert. Les recherches sur le domaine ne deviennent pas automatiquement des exigences du produit.

## 1. Problème à résoudre

**À formuler avec l'équipe.**

La consigne académique décrit la simulation de sources de mesures physiologiques, leur réception par un serveur, leur stockage et leur affichage sur un tableau de bord. Cette description ne suffit pas à définir le problème concret du point de vue des utilisateurs : situation rencontrée, difficulté, conséquences et besoin non satisfait. Cette formulation reste à construire collectivement.

## 2. Utilisateurs et contexte

**À valider.**

Les catégories d'acteurs documentées dans le domaine sont recensées dans [l'étude des métiers](analyse/monitorage-hospitalier/03-metiers/README.md). Les utilisateurs réellement ciblés par la première version, leurs responsabilités et leurs parcours doivent être explicitement retenus par l'équipe. Ne pas transformer tous les acteurs trouvés dans la recherche en utilisateurs du produit.

## 3. Proposition de valeur

**À formuler avec l'équipe.**

Ne pas déduire une proposition de valeur à partir des fonctions annoncées par les fabricants ou de la seule présence de fonctionnalités dans le cahier de décisions.

## 4. Périmètre actuellement documenté

Les éléments ci-dessous constituent la baseline consignée dans le cahier de décisions du 25 novembre 2026. Certains sont provisoires et restent révisables.

| Sujet | État actuel | Référence |
|---|---|---|
| Domaine | Monitorage hospitalier. | [Dossier de référence](analyse/monitorage-hospitalier/README.md) |
| Premier service | Réanimation adulte polyvalente. Décision de périmètre initiale, révisable. | [TUT-01](analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md) |
| Cible multi-services | Centrales locales par service et supervision transversale. Cible fonctionnelle retenue ; topologie technique non décidée. | [TUT-02 et TUT-05](analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md) |
| Première population | Adultes. Les profils pédiatriques et néonataux sont des extensions possibles, pas le périmètre initial. | [TUT-03](analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md) |
| Mobilité | Patients dans des lits identifiés ; changements de lit et déconnexions/reconnexions à gérer. Télémétrie et transports hors premier périmètre. | [TUT-04](analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md) |
| Communication réseau | La programmation réseau doit être réalisée en Java ; les autres technologies sont libres. | [Informations confirmées par le tuteur](analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md) |
| Fonctionnalités | Priorités provisoires F-01 à F-22 ; consulter le cahier de décisions pour les détails et critères. | [Fonctionnalités](analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md#2-fonctionnalités-attendues--comportements-du-système) |

**Limite importante :** la cible multi-services ne signifie pas que tous les services doivent être entièrement fonctionnels dans la première livraison. Second service de démonstration : Hicham a choisi le 24 décembre 2026 une version simple, avec la réanimation adulte et l'USC suivies par une seule centrale.

## 5. Fonctionnement attendu

**À construire à partir des parcours et besoins validés.**

Sources de travail :
- [Métiers et processus](analyse/monitorage-hospitalier/03-metiers/README.md) ;
- [Besoins et scénarios](analyse/monitorage-hospitalier/04-besoins/README.md) ;
- [Cadrage fonctionnel](analyse/monitorage-hospitalier/10-cadrage-fonctionnel/README.md).

Les parcours retenus, les comportements attendus et les critères d'acceptation devront être formulés avant de figer l'architecture.

## 6. Principes et limites connues

- Le projet est une simulation logicielle académique ; ne pas le présenter comme un dispositif clinique validé.
- Ne pas connecter le projet à un patient, à un moniteur réel ou à un SIH de production sans autorisations et validations explicites.
- Ne pas utiliser de données directement identifiantes de patients.
- Ne pas inventer de seuils, de recommandations ou de conduites médicales.
- Distinguer une mesure, un signal brut, une alarme et un état technique.

Les détails et justifications sont conservés dans le [dossier métier et médical](analyse/monitorage-hospitalier/README.md) et le [dossier normes et recommandations](analyse/monitorage-hospitalier/09-normes-et-recommandations/README.md).

## 7. Architecture et décisions majeures

**Architecture réalisée, à confirmer par l'équipe.** L'application [medical-monitoring](https://github.com/Hicha-m/medical-monitoring) est un seul programme Java : moniteurs simulés en sockets TLS, centrale web, base PostgreSQL. Ses choix sont justifiés dans ses [décisions d'architecture](https://github.com/Hicha-m/medical-monitoring/blob/main/docs/adr/README.md). Elle couvre deux services, la réanimation adulte et l'USC, suivis par une seule centrale, sans supervision transversale.

La cible fonctionnelle fait apparaître des moniteurs simulés, des centrales locales et une supervision transversale. Pour plusieurs services, la répartition en processus, serveurs et protocoles reste à concevoir à partir des besoins et contraintes.

Les décisions structurantes doivent être consignées dans le [cahier de décisions](analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md) et leur évolution dans le [journal d'arbitrages](analyse/monitorage-hospitalier/13-pilotage-projet/04-strategies-et-arbitrages-critiques.md). Ce document en présente une synthèse ; il ne crée pas de décisions supplémentaires.

## 8. Critères de réussite

**À définir avant les expérimentations.**

Les critères devront couvrir les parcours métier retenus, l'intégrité de l'association patient/appareil/mesure, le comportement réseau, les situations dégradées et les objectifs de performance. Les métriques et seuils cibles ne sont pas encore validés.

## 9. Questions produit encore ouvertes

- Quel problème utilisateur précis voulons-nous résoudre et dans quelle situation ?
- Quels utilisateurs sont prioritaires pour la première version ?
- Quelle proposition de valeur pouvons-nous défendre par rapport aux systèmes existants ?
- Quels parcours doivent être complets pour la livraison ?
- Quelle démonstration prouvera que le produit répond au besoin ?
- Quels critères mesurables permettront de juger sa réussite ?

Ces questions seront résolues progressivement avec l'équipe. Ne pas les remplir par des suppositions générées par un agent.
