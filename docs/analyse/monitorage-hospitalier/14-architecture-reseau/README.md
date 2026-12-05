# Architecture réseau et déploiement

**Statut :** dossier d'analyse — propositions et questions ouvertes, aucune architecture technique finale validée.  
**Phase du projet :** ANALYSE. Aucun code applicatif ni déploiement n'est autorisé par ce dossier.

## Objectif

Définir progressivement une architecture réseau et un modèle de déploiement capables de fonctionner avec un ou plusieurs serveurs, sans imposer une machine physique par fonction. Le système doit pouvoir être étudié d'abord sur une configuration minimale, puis étendu de manière explicite et documentée.

Ce dossier décrit les rôles logiques, les nœuds qui les hébergent et les profils de déploiement. Il ne présume pas encore des technologies, des adresses IP, des tailles de machines ou des fournisseurs d'infrastructure.

## Documents

1. [Modèle de déploiement de référence](01-modele-de-deploiement.md) — rôles logiques, nœuds, profils single/failover/distributed, témoin, ajout/retrait de nœuds et limites connues.
2. [Point d'entrée et distribution des connexions](02-point-entree-et-distribution-connexions.md) — découverte, disponibilité, distribution, connexions persistantes, contrôles de santé et sécurité du point d'entrée.

## Sujets à documenter ensuite

- Topologie, segmentation et plan d'adressage.
- Cycle de vie réseau et identité des moniteurs.
- Résilience, réplication, quorum, fencing et basculement.
- Sécurité réseau, modèle de menace et tests d'intrusion.
- TLS, authentification mutuelle, crypto-agilité et préparation PQC.
- WireGuard sur une passerelle Linux et accès distant.
- Plan de validation fonctionnelle, de charge, de résilience et de sécurité.

Ces sujets sont listés comme travaux futurs, pas comme choix déjà arrêtés.

## Règles de preuve et de décision

Chaque document distingue explicitement :
- **Fait sourcé** : élément appuyé par une source consultable.
- **Hypothèse** : affirmation à vérifier dans notre contexte.
- **Proposition** : option à comparer, non validée.
- **Décision provisoire** : orientation explicitement retenue par l'équipe, encore révisable.
- **Décision vérifiée** : choix confirmé par un test ou une preuve adaptée.
- **Question ouverte** : information manquante.

Une proposition ou une recommandation d'agent ne devient pas une décision de l'équipe sans validation explicite. Les choix structurants et leurs changements doivent être reportés dans le [cahier de décisions](../13-pilotage-projet/01-questionnaire-tuteur.md) et le [journal d'arbitrages](../13-pilotage-projet/04-strategies-et-arbitrages-critiques.md).

## Principes de conception à conserver

1. Le fonctionnement normal du monitorage local ne dépend pas d'Internet, du cloud ni du VPN.
2. Le nombre de rôles logiques n'impose pas le même nombre de machines : plusieurs rôles peuvent cohabiter sur un nœud si leurs contraintes le permettent.
3. Le nombre de nœuds et leur répartition sont définis par un profil de déploiement explicite.
4. Le changement de profil est une opération de reconfiguration contrôlée, pas un comportement implicite pendant l'exécution.
5. Les pannes et basculements prévus par le profil peuvent, eux, survenir pendant l'exécution.
6. Ajouter une machine doit répondre à un besoin mesuré ou à une exigence de séparation, de disponibilité ou de sécurité.
7. Chaque nœud, rôle, flux, dépendance et procédure d'exploitation doit être documenté.
8. Une architecture multi-actif ne garantit pas à elle seule la cohérence des données ni la tolérance aux pannes.
9. Les mécanismes de sécurité et de cryptographie doivent être remplaçables selon une politique versionnée ; les algorithmes et profils retenus seront documentés séparément.

## Limites

Le projet est une simulation académique. Les profils décrits servent à raisonner, expérimenter et démontrer des propriétés d'architecture. Ils ne constituent pas une architecture certifiée pour un usage clinique réel.
