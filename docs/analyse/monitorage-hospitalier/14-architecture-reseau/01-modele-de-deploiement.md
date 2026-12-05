# 01 — Modèle de déploiement de référence

**Version :** 0.1 — **Date :** 5 décembre 2026  
**Statut :** document d'analyse ; propositions de structuration, non décisions techniques finales.  
**Périmètre :** répartition des rôles logiques sur un ou plusieurs nœuds pour la simulation de monitorage hospitalier.

## 1. Objectif et principes

Nous voulons pouvoir étudier et exécuter le même système dans plusieurs configurations : un serveur unique, deux serveurs en principal/secours, ou plusieurs serveurs actifs avec répartition des connexions. Un témoin, un point d'entrée, une passerelle VPN ou un site externe pourront être ajoutés lorsqu'un besoin démontré le justifie.

Le modèle doit éviter deux erreurs :
- associer systématiquement un rôle logiciel à une machine physique ;
- ajouter des machines progressivement sans connaître leur responsabilité, leurs dépendances et leur justification.

**Principe central :** séparer le rôle logique, le nœud qui l'héberge et le profil de déploiement qui assemble les nœuds.

Le projet reste en phase ANALYSE. Ce document ne lance ni développement applicatif ni déploiement.

## 2. Vocabulaire et modèle

### 2.1 Rôle logique

Un rôle logique est une responsabilité du système, indépendamment de la machine qui l'exécute. Exemples :
- réception des connexions et flux des moniteurs ;
- authentification et autorisation des équipements ;
- traitement et distribution des observations ;
- persistance des mesures et événements ;
- supervision et interface centrale ;
- coordination/élection d'un nœud actif ;
- répartition des nouvelles connexions ;
- passerelle d'accès distant VPN ;
- observabilité et collecte des journaux.

La liste est une décomposition de travail. Elle ne signifie pas que chaque rôle doit devenir un processus, un conteneur ou un microservice.

### 2.2 Nœud

Un nœud est une unité d'exécution identifiée : machine physique, machine virtuelle ou instance de calcul. Il possède un identifiant stable dans l'inventaire, des capacités et des contraintes.

Un nœud peut héberger un ou plusieurs rôles. Inversement, un même rôle peut être répliqué sur plusieurs nœuds.

### 2.3 Profil de déploiement

Un profil décrit :
- les nœuds nécessaires ;
- les rôles hébergés sur chaque nœud ;
- les rôles actifs, passifs ou optionnels ;
- les relations réseau et de réplication ;
- le point d'entrée utilisé par les moniteurs ;
- les mécanismes de coordination et les limites de panne couvertes.

Le profil est choisi et validé avant le démarrage d'une instance de l'environnement. Les événements prévus par ce profil — perte d'un nœud, reconnexion, élection ou basculement — peuvent ensuite survenir à l'exécution.

**Changer de profil** (par exemple passer de `single` à `distributed`) est une opération de reconfiguration contrôlée : inventaire, configuration, migration éventuelle de l'état, validation et redémarrage ou procédure de transition explicitement conçue. Ce n'est pas un changement automatique et improvisé pendant le fonctionnement.

## 3. Catalogue initial des rôles

| ID | Rôle logique | Responsabilité | Peut-il être répliqué ? |
|---|---|---|---|
| R-INGEST | Réception | Accepter les connexions et messages des moniteurs | Oui, selon le profil |
| R-IDENTITY | Identité et contrôle d'accès | Authentifier les équipements et autoriser leurs actions | Oui, avec politique et clés cohérentes |
| R-PROCESS | Traitement | Valider, associer, ordonner et distribuer les observations/événements | Oui, avec règles de partitionnement et d'idempotence |
| R-DATA | Persistance | Stocker observations, événements, associations et état utile à la reprise | Selon la stratégie de stockage/réplication |
| R-SUPERVISION | Supervision | Fournir les vues locales et transversales | Oui, selon les besoins |
| R-ENTRY | Point d'entrée/répartition | Fournir une adresse ou un nom stable et diriger les nouvelles connexions | Oui, si le point d'entrée doit être hautement disponible |
| R-COORD | Coordination | Participer à l'élection, au quorum ou à l'arbitrage | Selon le mécanisme choisi |
| R-VPN | Passerelle distante | Terminer les tunnels VPN et appliquer les règles de routage | Oui, si la disponibilité distante l'exige |
| R-OBS | Observabilité | Collecter métriques, journaux et états de santé | Oui ou centralisé, selon le périmètre |

**Séparation importante des états :** l'identité technique d'un moniteur, son association active à un patient/lit et sa connexion réseau à un serveur sont trois éléments distincts. Une reconnexion ne doit pas, à elle seule, créer ou modifier une association patient/lit. Une réaffectation doit être versionnée et vérifiable afin qu'une ancienne session ne puisse pas continuer à publier dans le mauvais contexte. Cette responsabilité peut être portée par le traitement et la persistance ; elle n'impose pas un service ou un nœud supplémentaire.

La présence d'un rôle dans ce tableau ne signifie pas qu'il sera développé indépendamment. Les frontières logicielles seront choisies après analyse des besoins et de la complexité acceptable.

## 4. Inventaire des nœuds

Chaque environnement devra disposer d'un inventaire versionné. Le format exact (YAML, JSON ou autre) reste ouvert. Au minimum, chaque entrée devra décrire :

| Champ | Description |
|---|---|
| `node_id` | Identifiant stable et unique du nœud |
| `environment` | Environnement concerné (laboratoire, test, démonstration, etc.) |
| `failure_domain` | Domaine de panne : hôte, zone, site, réseau ou fournisseur |
| `capacity` | Ressources disponibles : CPU, mémoire, stockage et interfaces réseau |
| `roles` | Rôles logiques hébergés |
| `network_attachments` | Réseaux auxquels le nœud est connecté |
| `state` | Prévu, provisionné, actif, drainé, indisponible ou retiré |
| `dependencies` | Dépendances nécessaires à son fonctionnement |
| `owner` | Responsable de l'exploitation ou du suivi |
| `configuration_version` | Version de la configuration appliquée |

Les adresses, secrets, clés privées et données sensibles ne doivent pas être stockés en clair dans un inventaire versionné. L'inventaire décrit les références et les emplacements de gestion des secrets, pas les secrets eux-mêmes.

### Exemple conceptuel (non exécutable)

| Nœud | Rôles hébergés | État dans l'exemple |
|---|---|---|
| NODE-01 | Réception, traitement, persistance, supervision | Principal |
| NODE-02 | Réception, traitement, persistance, supervision | Secours ou actif |
| NODE-03 | Coordination/témoin | Optionnel |
| NODE-04 | Point d'entrée/répartition | Optionnel ; peut être cohébergé |
| NODE-05 | Passerelle VPN | Optionnel ; indépendant du chemin local des mesures |

Ce tableau illustre des rôles, pas une recommandation de cinq machines. Plusieurs lignes peuvent être regroupées sur un même nœud ; un rôle peut aussi être distribué entre plusieurs nœuds.

## 5. Profils de déploiement

### 5.1 Profil `single` — un seul nœud

**But :** disposer d'une configuration minimale reproductible et d'une référence de fonctionnement nominal.

- Un nœud héberge les rôles centraux nécessaires.
- Les moniteurs se connectent au point d'entrée de ce nœud.
- Aucun basculement applicatif automatique n'est garanti.
- La panne du nœud rend les fonctions centrales indisponibles jusqu'à sa récupération.

Ce profil sert de baseline pour mesurer la charge, la latence, les pertes et les ressources. Il ne doit pas être présenté comme résilient.

### 5.2 Profil `failover` — principal/secours

**But :** étudier la reprise d'un service après la panne du nœud actif.

- Un nœud est actif ; un autre est prêt à reprendre.
- L'état nécessaire à la reprise doit être répliqué ou reconstructible.
- Le mécanisme doit empêcher deux nœuds de se déclarer actifs simultanément.
- Les moniteurs doivent pouvoir retrouver un point d'entrée et se reconnecter après une panne.
- Les connexions persistantes existantes ne sont pas transférées magiquement : après perte du serveur, les clients détectent la rupture et établissent de nouvelles connexions.
- La disponibilité du point d'entrée est une dépendance distincte : le serveur applicatif de secours ne suffit pas si les moniteurs ne peuvent pas retrouver une adresse joignable.
- Le mécanisme de basculement du point d'entrée ne remplace ni l'élection du serveur applicatif actif, ni la réplication des données, ni le fencing. Ces mécanismes doivent être cohérents entre eux.

**Point non résolu :** deux nœuds seuls ne permettent pas toujours de distinguer une panne réelle d'une partition réseau. Un témoin, un quorum, un fencing fiable ou une procédure de basculement manuel peut être nécessaire selon les garanties visées.

#### Rôle du témoin

Un témoin participe à la décision de coordination/quorum ; il n'a pas vocation à recevoir les flux physiologiques des moniteurs.

Pour être utile, il doit être suffisamment indépendant des nœuds applicatifs en termes de domaine de panne. Un témoin hébergé sur le même hôte physique ou dépendant du même réseau défaillant peut ne pas apporter l'indépendance attendue.

Un quorum à trois participants votants peut tolérer la perte d'un participant dans certaines conceptions, mais le nombre trois ne suffit pas à garantir la sécurité. Il faut définir le protocole de consensus/élection, le fencing, les règles de perte de quorum et le comportement en cas de partition réseau. Ces mécanismes restent à étudier ; aucun algorithme de cluster n'est choisi ici.

**Limite :** un témoin n'est pas un serveur de secours et ne remplace ni la réplication des données ni le fencing.

### 5.3 Profil `distributed` — plusieurs nœuds actifs

**But :** répartir les connexions et/ou le traitement entre plusieurs nœuds actifs.

- Plusieurs nœuds acceptent et traitent des flux simultanément.
- Le point d'entrée distribue les nouvelles connexions selon une politique définie.
- La répartition peut être statique (affectation connue) ou dynamique (choix selon une politique de charge ou de disponibilité).
- Avec des connexions persistantes, la répartition se fait à l'établissement de la connexion ; elle ne répartit pas individuellement chaque mesure et ne déplace pas une session déjà ouverte lorsqu'un backend tombe.
- L'état partagé doit être conçu : partitionnement, réplication, cohérence, ordre, idempotence et propriété des sessions.
- Une panne d'un nœud doit avoir un comportement documenté : reconnexion, réaffectation, rejeu éventuel et traitement des doublons.

**Attention :** distribuer les connexions ne rend pas automatiquement le système tolérant aux pannes. Un load balancer ne réplique pas l'état métier, ne garantit pas la cohérence des données et ne déplace pas une connexion TCP déjà ouverte vers un autre serveur.

Le profil doit préciser si les moniteurs peuvent être réaffectés à un autre nœud après reconnexion et comment ce nœud retrouve le contexte nécessaire.

### 5.4 Extension multi-site / cloud

Un ou plusieurs nœuds externes pourront être ajoutés pour des scénarios de sauvegarde hors site, de reprise après sinistre, de supervision distante ou d'arbitrage indépendant.

Cette extension est secondaire et facultative. Le fonctionnement normal du monitorage local ne doit pas dépendre d'Internet ou de la disponibilité du fournisseur cloud. Une panne du lien inter-sites doit laisser le site local dans un état connu et sûr.

L'utilisation d'un fournisseur particulier n'est pas décidée. Les éventuels serveurs Oracle existants sont des ressources candidates pour des expériences futures, pas une dépendance de l'architecture de référence.

## 6. Point d'entrée et load balancing

Le point d'entrée est une responsabilité logique : les moniteurs doivent disposer d'une destination stable pour établir une nouvelle connexion.

Options à comparer dans un document dédié :
- adresse d'un serveur unique dans le profil `single` ;
- nom ou adresse virtuelle avec basculement dans le profil `failover` ;
- répartiteur de nouvelles connexions dans le profil `distributed` ;
- affectation statique des moniteurs à un nœud, si elle répond au besoin.

Un load balancer est un rôle logiciel et ne nécessite pas automatiquement une machine physique dédiée. Il peut être cohébergé avec les nœuds applicatifs ou répliqué sur plusieurs nœuds, à condition d'étudier l'isolation des pannes, les ressources, la sécurité et le mécanisme de disponibilité de son adresse.

Le choix entre proxy de niveau 4, proxy de niveau 7, répartition DNS, adresse virtuelle ou autre mécanisme est ouvert. Le protocole de communication et les connexions persistantes influenceront ce choix.

## 7. Passerelle VPN : rôle indépendant

Une passerelle VPN est un rôle d'accès distant, pas un serveur applicatif de monitorage et pas un membre obligatoire du cluster de traitement.

La piste retenue pour l'étude est WireGuard sur une machine Linux. Cette machine devra rester disponible pour permettre l'accès distant, mais elle peut être cohébergée avec un autre rôle si les contraintes de sécurité et de disponibilité le permettent.

Règles de séparation :
- les échanges normaux moniteurs ↔ serveurs restent sur le réseau local ;
- la perte d'Internet ou du VPN ne doit pas interrompre le fonctionnement local ;
- l'accès VPN est limité aux réseaux et services explicitement autorisés ;
- le VPN ne remplace pas l'authentification applicative des moniteurs ;
- la haute disponibilité de la passerelle VPN est une option secondaire, à traiter si le temps et les besoins le justifient.

L'usage de WireGuard, d'une passerelle Linux et éventuellement d'une solution d'échange de clés post-quantique sera détaillé dans un document séparé. Aucun déploiement VPN n'est décidé ici.

## 8. Sélection et changement de profil

Le profil est une configuration de déploiement déclarative, versionnée et contrôlée.

### Avant démarrage

1. Choisir le profil.
2. Charger l'inventaire des nœuds.
3. Vérifier que les rôles requis sont présents.
4. Vérifier capacités, réseaux, dépendances et versions.
5. Vérifier que les identités et secrets nécessaires sont disponibles.
6. Vérifier la compatibilité des versions de protocoles et de données.
7. Démarrer les rôles dans l'ordre de dépendance.
8. Effectuer les contrôles de santé et déclarer l'environnement prêt.

### Pendant l'exécution

Les événements suivants peuvent survenir sans changer de profil :
- perte et retour d'un nœud ;
- déconnexion/reconnexion d'un moniteur ;
- élection ou basculement prévu par le profil ;
- réaffectation d'une nouvelle connexion ;
- passage en mode dégradé ;
- indisponibilité temporaire d'un service.

### Changer de profil

Passer de `single` à `failover` ou `distributed` nécessite une opération de reconfiguration planifiée. Elle doit définir :
- les nouveaux nœuds et rôles ;
- l'état à transférer ou répliquer ;
- les changements de point d'entrée ;
- la compatibilité des données et des versions ;
- la fenêtre d'indisponibilité éventuelle ;
- le retour arrière ;
- les tests de validation après changement.

Aucun mécanisme de migration à chaud n'est présumé.

## 9. Procédure d'ajout et de retrait d'un nœud

### Ajouter un nœud

1. **Justification :** préciser le besoin (capacité, redondance, séparation, domaine de panne, accès distant ou expérimentation).
2. **Dimensionnement :** estimer CPU, mémoire, stockage, débit réseau et disponibilité attendue.
3. **Identité :** attribuer un identifiant et des justificatifs propres au nœud.
4. **Réseau :** définir ses interfaces, segments, routes, règles de filtrage et résolution de noms.
5. **Rôles :** préciser les rôles autorisés, leurs dépendances et les ports/flux nécessaires.
6. **Données :** définir s'il reçoit une copie, une partition ou aucun état métier.
7. **Sécurité :** appliquer le profil cryptographique, les secrets et les autorisations adaptés.
8. **Observabilité :** intégrer ses métriques, journaux, contrôles de santé et alertes.
9. **Validation :** exécuter les tests nominaux, de panne et de retrait pertinents.
10. **Documentation :** mettre à jour l'inventaire, le profil, les diagrammes, les ADR et les procédures d'exploitation.

### Retirer un nœud

1. Vérifier les rôles actifs et les dépendances.
2. Drainer ou réaffecter les connexions selon la procédure du profil.
3. Vérifier la réplication et la propriété des données/sessions.
4. Retirer le nœud du point d'entrée et de la coordination.
5. Révoquer ses identités, certificats, clés et autorisations.
6. Vérifier qu'aucune dépendance ne pointe encore vers lui.
7. Mettre à jour l'inventaire et conserver la trace de l'opération.

Un retrait forcé après panne est une procédure distincte du retrait planifié.

## 10. Matrice de comparaison initiale

| Critère | `single` | `failover` | `distributed` |
|---|---|---|---|
| Nombre minimal de nœuds applicatifs | 1 | 2 | 2 |
| Plusieurs nœuds actifs pour les flux | Non | Non, en fonctionnement nominal | Oui |
| Répartition des nouvelles connexions | Inutile | Optionnelle selon le mécanisme de reprise | Nécessaire ou affectation explicite |
| Protection et partage de l'état | Sauvegarde possible | État de reprise répliqué ou reconstructible | Propriété, partitionnement, partage ou réplication explicitement définis |
| Témoin | Non | Éventuellement, selon arbitrage et garanties | Selon mécanisme de coordination retenu |
| Tolérance à la panne d'un nœud applicatif | Non | Objectif du profil, sous conditions | À démontrer ; pas automatique |
| Complexité opérationnelle | Faible | Moyenne à élevée | Élevée |
| Usage principal | Baseline et simplicité | Continuité après panne | Répartition et montée en charge |

Les nombres indiqués concernent les nœuds applicatifs. Ils ne comptent pas les moniteurs, postes de supervision, équipements réseau ou rôles optionnels. Un témoin séparé peut augmenter le nombre total de nœuds.

## 11. Questions ouvertes à résoudre

1. Quel état doit être répliqué pour reprendre une session : identité du moniteur, association patient/session, dernières séquences, état des alertes, données non persistées et configuration ?
2. Quelle perte de données et quel délai de reprise sont acceptables pour chaque scénario de simulation ?
3. Le profil `failover` doit-il effectuer un basculement automatique ou manuel ?
4. Quel mécanisme d'arbitrage et de fencing est réalisable et testable dans le temps du projet ?
5. Le profil `distributed` répartit-il les moniteurs statiquement ou dynamiquement ?
6. Comment garantir qu'un moniteur n'a qu'un propriétaire actif et que deux serveurs ne traitent pas la même session de manière contradictoire ?
7. Quel type de point d'entrée convient aux connexions persistantes, et comment sa propre panne est-elle traitée ?
8. Comment définir la propriété d'une session moniteur, sa version d'affectation et le rejet des messages issus d'une ancienne session ?
9. Quelles garanties de livraison faut-il tester : accusé de réception, retransmission, déduplication, ordre et perte maximale de données ?
10. Comment les horloges des moniteurs et des serveurs sont-elles synchronisées et comment distinguer heure de mesure et heure de réception ?
11. Quels rôles peuvent cohabiter sur un même nœud sans créer un domaine de panne commun inacceptable ?
12. Quels scénarios justifieraient réellement un site externe ou un nœud cloud ?
13. Quelle configuration est réaliste à livrer et à démontrer avant l'échéance académique ?

## 12. Sources et références à compléter

Ce document formalise un modèle de travail, pas une affirmation de conformité ou une architecture validée. Les décisions de protocole, de consensus, de réplication et de haute disponibilité devront être accompagnées de sources techniques primaires et d'essais reproductibles.

Sources de départ à examiner lors des documents spécialisés :
- [RFC 9568 — VRRPv3](https://www.rfc-editor.org/rfc/rfc9568.html) pour le mécanisme de transfert de responsabilité d'une adresse de routeur virtuel ; il ne définit pas la réplication de l'état applicatif.
- [RFC 9293 — TCP](https://www.rfc-editor.org/rfc/rfc9293.html) pour le modèle de connexion et ses états ; les conséquences pour les connexions persistantes sont détaillées dans le document sur le point d'entrée.
- Documentation officielle de Keepalived/VRRP pour les adresses virtuelles et la disponibilité du point d'entrée.
- Documentation des répartiteurs de charge retenus pour les connexions persistantes et les contrôles de santé.
- Documentation des systèmes de consensus/cluster retenus pour quorum, élection et fencing.
- Documentation des bases de données retenues pour les garanties de réplication et de basculement.
- Documentation WireGuard pour le rôle de la passerelle VPN et les limites de disponibilité.
- Références NIST/IETF pour la crypto-agilité et les profils cryptographiques.

Aucune de ces technologies n'est choisie par ce document.

## 13. Historique

| Version | Date | Évolution |
|---|---|---|
| 0.1 | 5 décembre 2026 | Première formalisation du modèle rôles/nœuds/profils et des procédures d'extension. |
| 0.2 | 5 décembre 2026 | Clarification de la séparation identité/association/session, du rôle du point d'entrée et des questions de livraison et de reprise. |
