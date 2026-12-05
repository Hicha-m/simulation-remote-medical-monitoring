# 02 — Point d'entrée et distribution des connexions

**Version :** 0.1 — **Date :** 5 décembre 2026  
**Statut :** analyse comparative ; aucune technologie ni topologie finale validée.  
**Périmètre :** manière dont les moniteurs trouvent un service, atteignent un serveur et sont orientés vers un nœud applicatif.

## 1. Objectif

Définir ce que recouvre le « point d'entrée du cluster » sans confondre plusieurs responsabilités :

1. **Découverte :** comment un moniteur connaît l'adresse du service.
2. **Disponibilité :** comment cette adresse continue de mener vers un serveur joignable lorsqu'un nœud ou un composant tombe.
3. **Distribution :** comment une nouvelle connexion est affectée à un serveur parmi plusieurs.
4. **Propriété de session :** quel serveur est autorisé à traiter les données d'un moniteur donné et à retrouver son contexte.

Ces fonctions peuvent être assurées par un seul composant ou plusieurs mécanismes. Elles ne sont pas synonymes et ne doivent pas être considérées comme résolues par la seule présence d'un load balancer.

Le fonctionnement local des moniteurs doit rester indépendant d'Internet, du cloud et du VPN.

## 2. Contexte et hypothèses à vérifier

### Éléments établis pour le projet

- Les moniteurs sont des sources de données et les serveurs reçoivent leurs flux.
- La communication réseau doit être réalisée en Java.
- Le système doit pouvoir être étudié en mode single, failover et distributed.
- Un moniteur peut être déconnecté puis reconnecté, et peut être associé à un autre patient/lit.
- L'identité technique du moniteur doit être distinguée de son association active à un patient/lit.
- L'architecture doit permettre de tester la concurrence, les pannes et les reconnexions.

### Hypothèses encore ouvertes

- Le transport applicatif (TCP, UDP ou autre) n'est pas fixé par ce document.
- La durée de vie des connexions n'est pas encore confirmée. Les exemples ci-dessous traitent le cas important de connexions TCP persistantes, sans en faire une décision.
- Le protocole de messages, les accusés de réception, les séquences et la politique de retransmission restent à définir.
- Aucun produit de répartition ou de haute disponibilité n'est retenu.

Si le protocole final repose sur des connexions TCP persistantes, plusieurs conséquences s'appliquent : une connexion est établie entre deux extrémités, conserve un état pendant sa vie et doit être recréée après une rupture. Une nouvelle connexion peut être orientée vers un autre backend, mais une connexion existante ne se déplace pas automatiquement vers celui-ci.

## 3. Les quatre responsabilités à séparer

| Responsabilité | Question à laquelle elle répond | Exemples de mécanismes |
|---|---|---|
| Découverte | Quelle adresse le moniteur doit-il contacter ? | Adresse configurée, nom DNS local, configuration distribuée |
| Disponibilité | Qui répond à cette adresse en cas de panne ? | Adresse unique, adresse IP virtuelle, mécanisme de routage/failover |
| Distribution | Quel backend reçoit une nouvelle connexion ? | Connexion directe, affectation statique, proxy L4/L7 |
| Propriété de session | Quel backend est propriétaire du contexte du moniteur ? | Affectation explicite, registre partagé, partitionnement, reprise après reconnexion |

**Conséquence :** DNS, VRRP et un proxy TCP ne répondent pas au même problème. Un nom DNS peut fournir une adresse ; VRRP peut transférer la responsabilité d'une adresse virtuelle ; un proxy peut sélectionner un backend. Aucun de ces mécanismes ne définit à lui seul l'association moniteur/patient, l'état métier ou la réplication des données.

## 4. Options de point d'entrée

### 4.1 Connexion directe à un serveur

Le moniteur contacte directement l'adresse du serveur qui héberge le service.

**Avantages :**
- architecture facile à comprendre et à diagnostiquer ;
- peu de composants et peu de dépendances ;
- adaptée au profil single et à la première mesure de référence ;
- pas de composant de répartition supplémentaire.

**Limites :**
- l'adresse du serveur devient une dépendance directe du client ;
- une panne du serveur rend le service inaccessible ;
- en mode multi-nœuds, il faut une règle distincte pour savoir quel serveur contacter.

**Usage candidat :** baseline single. Elle sert aussi de référence de comparaison pour mesurer le coût et l'intérêt des mécanismes supplémentaires.

### 4.2 Nom DNS local

Le moniteur contacte un nom, par exemple un nom de service interne, plutôt qu'une adresse IP écrite dans sa configuration.

**Avantages :**
- découple le nom logique du serveur physique ;
- simplifie le changement d'adresse si les clients consultent à nouveau le DNS ;
- utile comme mécanisme de découverte, notamment lorsque les adresses évoluent.

**Limites :**
- le cache DNS des clients et des intermédiaires peut conserver une ancienne réponse ;
- le TTL ne garantit pas que tous les clients basculent immédiatement ;
- un nom DNS ne réplique pas l'application et ne transfère pas une connexion déjà établie ;
- un enregistrement contenant plusieurs adresses ne garantit pas à lui seul une distribution équilibrée, une détection d'état applicatif ou une propriété stable des sessions.

**Conclusion provisoire :** DNS peut être une couche de nommage utile, mais il ne doit pas être considéré comme le mécanisme unique de haute disponibilité ou de load balancing.

### 4.3 Adresse IP virtuelle avec basculement

Une adresse virtuelle est présentée par le nœud actuellement actif ; un autre nœud peut en reprendre la responsabilité si le premier devient indisponible. VRRP définit un mécanisme d'élection pour transférer la responsabilité d'un routeur virtuel sur un réseau compatible.

**Avantages :**
- les clients utilisent une adresse stable ;
- les clients n'ont pas besoin de connaître les adresses de tous les nœuds ;
- candidate pour le profil failover.

**Limites et conditions :**
- les nœuds doivent être reliés par une topologie réseau qui permet le mécanisme retenu ; VRRP n'est pas un mécanisme universel de basculement inter-sites ;
- la disponibilité réseau de l'adresse ne prouve pas que le service applicatif est prêt ;
- les contrôles doivent surveiller le service utile, pas uniquement la présence de la machine ou de son interface ;
- le transfert d'adresse ne réplique pas les données, ne restaure pas l'état d'une session et ne garantit pas l'absence de deux serveurs actifs ;
- une partition réseau peut créer des comportements divergents si l'arbitrage et le fencing ne sont pas traités séparément.

**Conclusion provisoire :** une adresse virtuelle pourrait rendre l'accès plus stable dans un profil principal/secours, mais elle ne constitue pas à elle seule la solution de failover applicatif.

### 4.4 Proxy TCP / load balancer de niveau 4

Un proxy de niveau 4 reçoit une connexion réseau puis l'établit vers un backend. Il peut distribuer les nouvelles connexions selon une politique et retirer un backend de la sélection lorsqu'un contrôle de santé le déclare indisponible.

**Avantages :**
- peut répartir des connexions TCP sans comprendre le format des messages applicatifs ;
- permet plusieurs backends actifs ;
- centralise les contrôles de disponibilité et la politique d'affectation des nouvelles connexions ;
- adapté à l'étude du profil distributed si le protocole final est bien TCP.

**Limites :**
- le proxy lui-même devient une dépendance critique s'il n'est pas redondé ;
- une vérification TCP qui confirme seulement qu'un port accepte une connexion ne prouve pas que l'application peut traiter les mesures correctement ;
- un backend qui tombe interrompt ses connexions persistantes ; les clients doivent détecter la rupture et se reconnecter ;
- le proxy ne déplace pas automatiquement une connexion existante et ne reconstitue pas le contexte du moniteur sur un autre backend ;
- la répartition par connexion peut créer une charge inégale si les sessions ont des durées ou des débits très différents.

**Point important :** si un moniteur garde une seule connexion persistante et y envoie toutes ses mesures, le load balancer choisit un backend à l'ouverture de cette connexion. Il ne répartit pas chaque mesure entre plusieurs serveurs.

### 4.5 Proxy de niveau 7

Un proxy de niveau applicatif peut interpréter le protocole, examiner les requêtes et appliquer des règles plus fines.

**Avantages possibles :**
- contrôles de santé qui interrogent une fonction applicative ;
- règles de distribution tenant compte du protocole ;
- routage fondé sur des informations applicatives lorsque le protocole le permet.

**Limites :**
- le protocole doit être compris et pris en charge ;
- cela ajoute une dépendance fonctionnelle et de configuration ;
- si le protocole est un flux TCP propriétaire ou binaire, un proxy HTTP ne convient pas automatiquement ;
- terminer TLS au proxy déplace la frontière de confiance : le proxy devient un point qui authentifie ou voit le trafic déchiffré.

**Conclusion provisoire :** ne pas choisir une solution L7 tant que le protocole applicatif n'est pas défini et que son intérêt n'est pas démontré.

### 4.6 Affectation statique des moniteurs aux serveurs

Chaque moniteur est configuré ou associé à un serveur cible précis. Une règle de répartition peut être définie dans la configuration plutôt que confiée à un load balancer.

**Avantages :**
- comportement explicite et facile à reproduire ;
- permet de tester plusieurs serveurs sans introduire immédiatement un répartiteur ;
- peut simplifier la propriété des sessions et le diagnostic.

**Limites :**
- la configuration et les réaffectations doivent être gérées ;
- une panne du serveur ciblé exige une stratégie de secours côté client ou dans un registre de correspondance ;
- un changement de serveur ne doit pas laisser deux propriétaires actifs pour un même moniteur ;
- cette approche peut devenir lourde si le nombre de moniteurs augmente.

**Conclusion provisoire :** une bonne option de laboratoire pour comparer les effets d'une distribution sans ajouter immédiatement un proxy.

## 5. Comparaison par profil

| Profil | Point d'entrée minimal candidat | Question centrale | Ce que le mécanisme ne résout pas |
|---|---|---|---|
| single | Connexion directe à une adresse ou à un nom local | Quelle est la capacité maximale d'un serveur ? | Panne du serveur |
| failover | Adresse stable transférée vers le nœud actif, ou découverte avec basculement | Comment garantir qu'un seul serveur traite les sessions et que les clients retrouvent le service ? | Réplication, fencing, reprise de session |
| distributed | Proxy L4 redondé ou affectation explicite côté client | Comment répartir les nouvelles connexions et retrouver le propriétaire après reconnexion ? | Cohérence des données, état des sessions, panne du proxy si unique |

Il n'est pas nécessaire que le mécanisme du profil distributed soit plus complexe que nécessaire. Si une affectation statique répond au scénario et permet une mesure comparable, elle doit rester dans les options.

## 6. Cycle de vie technique d'une connexion

Le flux ci-dessous est un modèle d'analyse, pas une spécification de protocole :

1. Le moniteur dispose d'une identité technique propre.
2. Il découvre l'adresse du service selon la configuration du profil.
3. Il établit une nouvelle connexion.
4. Le serveur authentifie l'équipement et vérifie qu'il est autorisé.
5. Le système vérifie quelle session et quelle association moniteur/patient/lit sont actuellement valides.
6. La connexion est rattachée à un propriétaire serveur, explicitement ou via un mécanisme partagé.
7. Le moniteur transmet ses observations.
8. En cas de rupture, le moniteur détecte l'échec, applique une politique de reconnexion et rétablit une nouvelle connexion.
9. Le serveur récepteur retrouve le contexte valide et rejette les messages périmés ou dupliqués selon les règles qui auront été définies.

### Informations à prévoir dans le contrat de messages

À étudier avant de choisir la stratégie de distribution :

- identifiant stable du moniteur ;
- identifiant/époque de session ou version d'affectation ;
- numéro de séquence par source ;
- horodatage de la mesure et, séparément, heure de réception ;
- mécanisme d'accusé de réception éventuel ;
- règles de retransmission, de déduplication et d'ordre ;
- comportement lorsque le moniteur a changé de patient/lit pendant une déconnexion.

Il ne s'agit pas de décider ici d'un format ou d'un transport. Ces éléments permettent de vérifier qu'une réaffectation ou un basculement ne mélange pas deux sessions.

## 7. Contrôles de santé : ne pas confondre les niveaux

Un nœud peut être allumé sans que le service soit prêt à recevoir des observations. Les contrôles doivent donc distinguer au minimum :

| Niveau | Ce qui est vérifié | Limite |
|---|---|---|
| Machine/réseau | Hôte joignable, interface disponible | Ne prouve pas que l'application fonctionne |
| Processus/port | Processus démarré, port ouvert | Ne prouve pas que le traitement est opérationnel |
| Application | Réponse à un contrôle fonctionnel et dépendances minimales disponibles | Ne prouve pas qu'un flux de bout en bout fonctionne |
| Flux de bout en bout | Connexion, authentification, réception et persistance d'un message de test | Plus représentatif, mais plus coûteux et doit être isolé des données réelles |

Un contrôle de santé doit éviter de déclarer disponible un serveur qui accepte des connexions mais ne peut plus enregistrer les mesures.

Il faut également distinguer :
- la santé du serveur ;
- la disponibilité de l'adresse d'entrée ;
- l'état de la connexion du moniteur ;
- la fraîcheur des données reçues.

Une connexion TCP encore ouverte ne garantit pas qu'un moniteur transmet effectivement des observations récentes. Le signalement d'une absence de données relève d'un contrôle distinct de la simple disponibilité du port.

## 8. Sécurité du point d'entrée

Le point d'entrée fait partie de la surface d'attaque et doit être inclus dans le modèle de menace.

Deux modes de traitement TLS restent à comparer :

- **Pass-through :** le proxy relaie le flux chiffré sans terminer TLS. L'authentification TLS reste entre le moniteur et le serveur applicatif ; le proxy ne peut pas appliquer de règles fondées sur le contenu déchiffré.
- **Terminaison TLS au proxy :** le proxy établit la session TLS avec le moniteur puis une autre liaison vers le backend. Il devient alors un composant de confiance qui doit authentifier correctement le moniteur, protéger les clés et sécuriser la liaison interne.

Dans les deux cas, l'authentification applicative du moniteur reste nécessaire. Le point d'entrée ne doit pas permettre qu'une identité déclarée par le client soit considérée comme fiable sans preuve.

Le choix dépendra du profil cryptographique, du besoin d'authentification mutuelle, du protocole et de la capacité à gérer les certificats/identifiants. Il n'est pas arrêté ici.

## 9. Scénarios de panne à valider

| Scénario | Résultat attendu à définir et mesurer |
|---|---|
| Un backend applicatif tombe | Les nouvelles connexions évitent le backend défaillant ; les clients déjà connectés détectent la rupture et se reconnectent |
| Le processus applicatif est bloqué mais le port reste ouvert | Le contrôle applicatif doit pouvoir détecter l'indisponibilité si le contrôle est conçu pour cela |
| Le proxy unique tombe | Le scénario doit montrer l'indisponibilité du point d'entrée ; le profil doit préciser comment le proxy est redondé ou assumé comme point unique |
| Le nœud qui détient l'adresse virtuelle tombe | Le transfert de responsabilité est mesuré ; l'application et l'état doivent être vérifiés séparément |
| Une partition réseau isole les nœuds | Aucun double propriétaire ne doit traiter contradictoirement une même session |
| Le moniteur se reconnecte sur un autre backend | Le contexte valide est restauré ; les doublons, trous de séquence et messages périmés sont identifiés |
| Le moniteur est réaffecté à un autre patient/lit pendant une coupure | L'ancienne session ne doit pas publier dans la nouvelle association |
| DNS conserve une ancienne réponse | Le délai réel de reprise est mesuré avec le comportement des clients et de leur cache |
| Tous les backends sont indisponibles | Le moniteur reçoit un échec détectable et suit une politique de reconnexion bornée, sans boucle agressive |
| La passerelle VPN ou Internet tombe | Le chemin local moniteur-serveur continue à fonctionner |

## 10. Mesures nécessaires avant de sélectionner une option

La décision doit se baser sur des paramètres mesurés ou explicitement fixés :

- nombre de moniteurs simultanés ;
- nombre de connexions par moniteur ;
- durée moyenne et maximale d'une connexion ;
- fréquence des observations et débit moyen/pic ;
- taille moyenne et maximale des messages ;
- temps de reconnexion après rupture ;
- délai maximal de reprise attendu ;
- nombre de connexions que le serveur et le point d'entrée doivent soutenir ;
- temps de réponse des contrôles de santé ;
- comportement en cas de perte d'un message ou de duplication ;
- impact d'une panne du composant d'entrée lui-même.

Les mesures doivent être réalisées d'abord en connexion directe, puis comparées à la même charge avec l'option de distribution étudiée. Sans baseline, il sera difficile d'attribuer le coût observé au proxy, au réseau ou au serveur applicatif.

## 11. Orientation de travail — sans décision technique

À ce stade, le chemin d'étude raisonnable est :

1. conserver la connexion directe comme référence du profil single ;
2. étudier séparément la découverte de l'adresse et le transfert de l'adresse pour le profil failover ;
3. comparer, pour le profil distributed, l'affectation statique et un proxy TCP, seulement après confirmation du transport et du caractère persistant des connexions ;
4. définir la propriété d'une session moniteur et les règles de reprise avant de sélectionner le mécanisme de répartition ;
5. mesurer aussi la disponibilité du point d'entrée, qui pourrait sinon devenir le nouveau point unique de panne.

**Aucune décision n'est prise** sur HAProxy, Keepalived, VRRP, DNS, adresse virtuelle, proxy L4/L7 ou affectation statique.

## 12. Références techniques

- [RFC 9293 — Transmission Control Protocol (TCP)](https://www.rfc-editor.org/rfc/rfc9293.html) — modèle et états d'une connexion TCP.
- [RFC 9568 — Virtual Router Redundancy Protocol (VRRP) Version 3](https://www.rfc-editor.org/rfc/rfc9568.html) — élection et transfert de responsabilité pour une adresse de routeur virtuel.
- [Keepalived — Documentation](https://keepalived.org/documentation/) — fonctions VRRP, vérification de serveurs et IPVS.
- [Keepalived — Configuration synopsis](https://keepalived.org/documentation/user-guide/configuration-synopsis/) — configuration de VRRP et des serveurs virtuels.
- [HAProxy — Configuration Manual](https://docs.haproxy.org/3.3/configuration.html) — modes TCP/HTTP et contrôles de santé ; les contrôles par défaut et applicatifs n'apportent pas le même niveau d'information.

Les documentations de produits servent à comparer les capacités et les prérequis, pas à choisir un produit par avance.

## 13. Questions encore ouvertes

1. Quel transport et quel protocole applicatif sont réellement retenus pour les moniteurs ?
2. Une connexion représente-t-elle un moniteur entier, un canal de mesure ou une session temporaire ?
3. Les clients peuvent-ils recevoir une liste de serveurs ou doivent-ils utiliser une adresse unique ?
4. La distribution statique est-elle suffisante pour le nombre de moniteurs prévu ?
5. Le backend propriétaire d'un moniteur est-il enregistré localement, partagé ou recalculé ?
6. Que doit-il se passer si un moniteur se reconnecte sur un autre backend ?
7. Quel contrôle de santé représente réellement la capacité à recevoir et persister une observation ?
8. Le TLS est-il terminé par l'application ou par le point d'entrée ?
9. Quel délai de reprise et quelle perte de données sont acceptables pour les tests du projet ?

## 14. Historique

| Version | Date | Évolution |
|---|---|---|
| 0.1 | 5 décembre 2026 | Première comparaison des mécanismes de découverte, disponibilité, distribution et propriété de session. |
