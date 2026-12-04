# Référence fonctionnelle V1 — benchmark de systèmes de monitorage existants

**Date de vérification :** 4 décembre 2026  
**Statut :** baseline de référence proposée à partir de documentations fabricants, d'un jeu de signaux acquis en réanimation et de sources institutionnelles. Ce document ne transforme pas les propositions en décisions validées par l'équipe.  
**Objectif :** éviter de concevoir un système abstrait en partant de zéro. Définir un premier comportement fonctionnel cohérent avec des centrales réellement commercialisées et des données hospitalières réutilisables.

## 1. Principe de référence

Le produit à réaliser est une **simulation logicielle** d'un système de monitorage hospitalier. Il ne remplace ni un moniteur médical certifié ni une centrale utilisée pour des soins réels.

La référence fonctionnelle retenue pour l'étude est un ensemble composé de :

1. moniteurs multiparamétriques simulés au chevet ;
2. une centrale locale affichant plusieurs patients et leurs alarmes ;
3. une supervision transversale capable de consulter plusieurs centrales ;
4. un historique des mesures, alarmes, changements d'affectation et incidents techniques.

Le moniteur de chevet reste représenté : la centrale collecte et présente les informations, elle ne remplace pas l'équipement local. Les fonctions communes observées chez plusieurs fabricants servent de modèle fonctionnel ; les capacités commerciales particulières ne deviennent pas des exigences automatiques du projet.

## 2. Benchmark des centrales de surveillance

Les informations suivantes proviennent des documentations fabricants. Elles décrivent des capacités annoncées, pas des performances mesurées indépendamment.

| Système | Vue multi-patients et capacité annoncée | Fonctions documentées utiles au projet |
|---|---|---|
| **GE CARESCAPE Central Station** [H04] | Jusqu'à 4 courbes en temps réel pour chacun de 16 patients ; jusqu'à 9 courbes pour un patient sélectionné. | Admission, sortie et déplacement des patients ; paramètres et alarmes ; télémétrie ; distinction entre alarmes secondaires des moniteurs de chevet et alarmes primaires des émetteurs de télémétrie ; historique Full Disclosure selon options. |
| **Dräger Infinity CentralStation Wide** [H08] | Surveillance des alarmes pour 32 ou 64 patients selon configuration ; écran principal configurable jusqu'à 16 patients en écran partagé. | Centralisation en temps réel des données, alarmes et historiques ; archivage annoncé de données complètes et d'événements sur 120 heures ; données issues de ventilateurs et appareils d'anesthésie Dräger connectés. |
| **Mindray BeneVision CMS** [H05] | Jusqu'à 16 patients affichés simultanément ; jusqu'à 64 lits gérés par station ; réseau annoncé jusqu'à 1 200 dispositifs patient. | Connexion de moniteurs filaires, sans fil et de télémétrie ; communication bidirectionnelle avec les moniteurs ; historique Full Disclosure annoncé jusqu'à 240 heures ; intégration eGateway / HL7 IHE-PCD. |

### 2.1 Ce que l'on peut raisonnablement reprendre

Les trois familles de centrales confirment l'intérêt fonctionnel d'un socle commun :

- une vue multi-patients ;
- la consultation détaillée d'un patient ;
- l'affichage des paramètres, courbes et alarmes disponibles ;
- la gestion de l'identité de démonstration, du lit et de l'affectation de l'appareil ;
- la consultation d'un historique ;
- la distinction entre événements liés au patient et états techniques de l'équipement.

Les fonctions avancées (contrôle distant de moniteurs, intégration DPI, accès mobile, intégration ventilateur/anesthésie, grande capacité d'archivage) sont propres à certaines gammes, versions et options. Elles ne sont pas nécessaires pour démontrer le premier socle.

### 2.2 Dimensionnement : repère, pas norme

Une vue de 16 patients apparaît dans les documentations GE et Mindray ; Dräger documente également une vue principale pouvant afficher 16 patients en écran partagé. Une étude de réanimation polyvalente au CH de Tourcoing décrit par ailleurs 16 lits et un lit de pré-admission [H137].

**Proposition de test de charge : 16 flux simultanés visibles sur une centrale**, alignés sur les vues multi-patients documentées.

La maquette physique actuelle du projet ne contient toutefois que **six lits de réanimation** (REA-BED-01 à REA-BED-06). Pour ne pas faire passer une charge de test pour une capacité spatiale déjà modélisée, le jeu de référence sépare deux scénarios :

- **REF-REA-6** : six moniteurs et six patients synthétiques associés aux six lits existants ; test d'intégration fonctionnelle et de cohérence patient/lit/appareil.
- **LOAD-16** : seize flux virtuels pour tester ingestion et affichage multi-patients ; les slots virtuels n'ont aucun identifiant de lit et ne figurent pas sur la carte de l'établissement.

Le nombre 16 reste un repère de test issu des exemples documentés, pas une capacité universelle des réanimations françaises, une performance garantie ni une décision clinique. Une éventuelle extension de la maquette à 16 lits nécessiterait une décision séparée et une mise à jour explicite de facility-map-v1.json.

## 3. Données de monitorage issues d'une réanimation réelle

### 3.1 Barcelona SICU Signals — source prioritaire pour les courbes

La base *Continuous high-density physiological signals from a surgical intensive care unit at Hospital Clínic de Barcelona* a été publiée sur PhysioNet le **19 octobre 2026** [H124]. Elle provient d'une réanimation chirurgicale de 13 lits de l'Hospital Clínic de Barcelona.

Données publiées :

- 4 349 enregistrements ;
- environ 20 500 heures de monitorage sur douze mois ;
- environ 82 Go ;
- 43 catégories de signaux publiées : 9 formes d'onde et 34 catégories numériques/dérivées ;
- acquisition par VitalRecorder relié à des moniteurs Philips IntelliVue ; l'acquisition décrite est locale et décentralisée, sans transmission réseau.

Les fréquences documentées sont propres à cette installation et à cette base :

| Signal | Fréquence d'échantillonnage publiée |
|---|---:|
| ECG | Jusqu'à 500 Hz |
| Pléthysmographie / PPG | 125 Hz |
| Pression artérielle invasive | 125 Hz |
| Capnographie | 62,5 Hz |
| Respiration | 62,5 Hz |
| Courbes de débit et pression ventilatoires | 62,5 Hz |
| Tendances numériques (HR, SpO₂, RR, BP, etc.) | 1 Hz |

Disponibilité des signaux dans les enregistrements valides de la base :

| Catégorie | Présence dans les enregistrements |
|---|---:|
| Fréquence cardiaque (HR) | 99,9 % |
| SpO₂ | 99,8 % |
| Pression artérielle moyenne (BP_MEAN) | 99,0 % |
| Pression systolique / diastolique (SBP / DBP) | 98,9 % |
| Fréquence respiratoire (RR) | 95,7 % |
| Forme d'onde ECG | 94,7 % |
| Forme d'onde PPG | 94,8 % |
| Forme d'onde respiratoire | 75,3 % |
| Forme d'onde de pression artérielle | 49,4 % |
| Forme d'onde CO₂ | 25,2 % |

**Interprétation correcte :** ces pourcentages décrivent la disponibilité dans ce corpus anonymisé. Ils ne constituent ni des taux de prescription, ni une obligation clinique, ni une garantie de présence pour chaque patient ou chaque moniteur.

Limites importantes :

- le jeu a été anonymisé ; les identifiants patients, lits et appareils ainsi que les horodatages absolus ont été retirés ;
- les temps sont relatifs au début de chaque enregistrement ;
- les valeurs de pression artérielle systolique, diastolique et moyenne unifient plusieurs origines (invasive et non invasive) ; le corpus ne permet donc pas toujours de les séparer ;
- certains signaux rares ou sensibles ont été exclus, notamment la pression veineuse centrale, la pression artérielle pulmonaire et certaines températures ;
- la disponibilité des courbes ventilatoires dépend de l'intégration et du modèle de ventilateur.

La base est publiée sous licence **CC BY 4.0** et peut être téléchargée publiquement. Son volume total (environ 82 Go) justifie de sélectionner quelques enregistrements documentés pour le premier essai, plutôt que de télécharger ou de traiter tout le corpus.

Le jeu de référence V1 retient comme **candidat de téléchargement** `vitals_00008.vital` : la table de métadonnées publiée indique 1 962,7 secondes (32,7 min), 26 pistes (6 waveform, 20 numériques) et 3,05 MB. Le nombre de pistes ne permet pas de déduire leur nom : leur inventaire réel doit être lu dans le fichier avec la bibliothèque VitalDB avant de choisir un signal. Le jeu ne reconstruit aucun patient, lit ou appareil à partir de cet enregistrement.

### 3.2 MIMIC-IV Demo — source complémentaire pour les parcours patient

MIMIC-IV Demo 2.2 contient un sous-ensemble public de 100 patients du Beth Israel Deaconess Medical Center [H110]. Il fournit des tables structurées relatives aux admissions, séjours ICU, mouvements et observations chartées.

Il est adapté pour étudier ou rejouer des **parcours administratifs et des mouvements entre unités**. Il ne fournit pas, à lui seul, les paquets réseau natifs d'un moniteur de chevet ni un flux complet de courbes haute résolution. La version complète de MIMIC-IV est soumise à une procédure d'accès credentialed, à une formation et à un accord d'utilisation ; le démonstrateur est publiquement accessible sous licence ODbL [H110].

**Ne pas fusionner artificiellement les identités MIMIC et Barcelona :** ces deux ressources n'ont pas de lien patient entre elles. Le projet peut utiliser des mouvements MIMIC d'un côté, des signaux Barcelona de l'autre, et créer des identifiants de démonstration synthétiques qui relient les scénarios logiciels sans prétendre qu'il s'agit du même patient réel.

## 4. Baseline fonctionnelle proposée pour la première version

Les éléments ci-dessous constituent une proposition de référence. Ils devront être confrontés au temps de réalisation et aux essais ; ils ne sont pas des décisions cliniques.

### 4.1 Vue centrale multi-patients

Pour chaque lit surveillé, la vue centrale devrait au minimum permettre de reconnaître :

- l'identifiant de démonstration du patient et le lit ;
- le moniteur associé et son état de connexion ;
- les dernières valeurs numériques disponibles ;
- l'heure de la dernière mesure reçue et un état de fraîcheur ;
- les états de qualité disponibles ;
- l'existence d'une alarme active et son état de traitement.

La vue centrale sert à repérer et sélectionner un patient. Une vue détaillée permet ensuite d'examiner ses paramètres, les courbes disponibles, les événements et l'historique.

### 4.2 Paramètres candidats pour le profil adulte initial

À partir des signaux les plus fréquemment publiés dans Barcelona SICU Signals et des familles de paramètres documentées dans les centrales :

| Niveau proposé | Paramètres / signaux | Justification et limite |
|---|---|---|
| **Socle numérique** | HR, SpO₂, pression artérielle (SBP/DBP/mean), RR | Présence élevée dans le corpus Barcelona ; paramètres également couverts par les documentations de centrales. La source et la méthode de mesure doivent rester identifiables. |
| **Courbes prioritaires** | ECG et PPG | Présence supérieure à 94 % dans le corpus ; deux exemples de formes d'onde de monitorage multiparamétrique. |
| **Courbe complémentaire** | Respiration | Présente dans 75,3 % des enregistrements ; utile pour étendre le démonstrateur après le premier flux. |
| **Extension** | Courbe de pression artérielle, CO₂/capnogramme, données ventilatoires, température | Présence plus variable ou dépendante d'un appareil/intégration ; à intégrer seulement lorsque la source choisie et le temps de réalisation le permettent. |

Cette proposition ne prétend pas définir les paramètres cliniquement nécessaires à chaque patient. Les limites d'alarme et les profils restent hors de toute prétention clinique ; les valeurs de démonstration devront être explicitement synthétiques ou documentées comme données de recherche.

### 4.3 Cycle de vie fonctionnel minimal

Le premier système doit permettre de démontrer, de bout en bout :

1. créer un patient et un séjour de démonstration ;
2. affecter le patient à un service, un lit et une session de monitorage ;
3. associer un moniteur simulé ;
4. recevoir et horodater des mesures provenant de ce moniteur ;
5. mettre à jour la vue centrale sans rafraîchissement manuel ;
6. consulter les détails et l'historique ;
7. recevoir une alarme physiologique simulée ou un incident technique ;
8. acquitter l'alarme sans la confondre avec sa résolution ;
9. transférer le patient vers un autre service / une autre centrale sans perdre l'historique ;
10. rendre visibles les interruptions et la reprise après une coupure.

Une perte de données, une mesure périmée ou une association patient/appareil incertaine doit être affichée comme telle ; elle ne doit pas être remplacée silencieusement par une valeur normale.

### 4.4 Alarmes : s'inspirer des mécanismes, pas inventer une pratique clinique

La HAS documente des événements où les alarmes techniques, le report central/inter-chevet, les réglages, la formation et l'organisation du service ont contribué à la détection ou à la non-détection d'une situation [H128]. Elle rappelle le report possible vers la centrale, les moniteurs des autres chambres, des répétiteurs et, selon l'organisation, des dispositifs portatifs.

Pour la simulation initiale :

- distinguer alarme physiologique simulée, alarme technique et incident réseau ;
- conserver la provenance de l'alarme ;
- représenter au minimum les états active, acquittée et résolue ;
- ne pas considérer l'acquittement comme une résolution ;
- conserver la trace de l'alarme et des actions utilisateur ;
- utiliser des seuils synthétiques explicitement non cliniques tant qu'aucun professionnel n'a validé un profil.

Le routage vers de vrais téléphones, pagers ou équipes de soins n'est pas nécessaire au démonstrateur.

## 5. Stratégie de données proposée

| Besoin du projet | Source recommandée | Usage | Ce qu'il ne faut pas prétendre |
|---|---|---|---|
| Courbes physiologiques réalistes | Barcelona SICU Signals [H124] | Lire quelques enregistrements et rejouer ECG/PPG, puis éventuellement respiration ou pression. | Ne pas reconstituer les identités, lits, dates absolues ou associations de dispositifs supprimés. |
| Parcours patient et transferts | MIMIC-IV Demo [H110–H112] | Créer des scénarios d'admission, de séjour, de changement d'unité et de sortie. | Ne pas appeler les observations chartées « flux natif du moniteur ». |
| Charge multi-moniteurs et scénarios reproductibles | Générateur synthétique déterministe | Simuler 16 appareils simultanés, des cadences contrôlées, des déconnexions, des défauts de capteur et des alarmes. | Ne pas présenter ces événements comme des événements cliniques réels. |
| Cas d'alarmes documentés | HAS / ANSM et bases de challenge selon le cas [H125, H128, H129] | Construire les scénarios d'essai et les critères de traçabilité. | Ne pas inventer de seuil clinique ni généraliser un cas local. |

Les données source doivent être conservées sans modification. Les transformations, le mapping vers les identifiants fictifs, les accélérations temporelles et les événements ajoutés doivent être traçables.

## 6. Correspondance avec le questionnaire du tuteur

| Question | Ce que la référence permet déjà d'étayer | Ce qui reste réellement ouvert |
|---|---|---|
| **TUT-01 à TUT-06** | Service adulte initial, cible multi-services, lit fixe, centrales locales/supervision, première liste de fonctionnalités et familles de rôles sont déjà consignés dans le cahier de décisions. | Faisabilité détaillée, périmètre des extensions et matrice finale des permissions. Ne pas approfondir les responsabilités cliniques sans interlocuteur métier. |
| **TUT-07 — Paramètres** | Le dictionnaire des paramètres, les moniteurs fabricants et Barcelona SICU permettent de proposer HR, SpO₂, BP et RR comme socle de données. | Le sous-ensemble final à implémenter et les différences exactes entre PNI et PAI lorsque la source ne les distingue pas. |
| **TUT-08 — Courbes** | Les formats, fréquences et courbes réelles sont documentés dans H124 et le dossier « Courbes et données brutes ». | Le nombre de canaux simultanés et les courbes réellement livrées ; cela doit être dimensionné par essai. |
| **TUT-09 — Origine des données** | Barcelona pour les courbes, MIMIC-IV Demo pour les parcours, données synthétiques pour la concurrence et les défauts. | Les enregistrements précis retenus, leur préparation et les licences/citations dans le dépôt. |
| **TUT-10 — Qualité** | Les états GOOD/SUSPECT/INVALID/STALE et les artefacts sont recensés dans le dossier qualité. | Les segments de référence et les résultats attendus de chaque scénario qualité. |
| **TUT-11 — Seuils et profils** | Les documentations fabricants et la HAS montrent que les paramètres/limites sont configurés et adaptés ; la HAS rappelle une vérification à l'admission et à chaque prise de poste [H128]. | Aucun seuil clinique ne doit être choisi par l'équipe sans source et validation appropriées. Pour le démonstrateur, utiliser des paramètres fictifs étiquetés non cliniques. |
| **TUT-12 à TUT-14 — Alarmes, relève et transfert** | Les produits et la HAS décrivent des mécanismes de report ; les parcours MIMIC documentent des mouvements entre unités. | Les destinataires humains, délais d'escalade et règles de relève exactes sont dépendants de l'établissement. Les simuler comme règles configurables, sans les déclarer universelles. |
| **TUT-15 et TUT-16 — Données patient** | Le dossier patient minimal, les identifiants fictifs, les séjours et mouvements sont documentés ; MIMIC peut illustrer les parcours. | Le jeu exact de champs de démonstration ; aucune intégration DPI/INS réelle n'est nécessaire dans le premier périmètre. |
| **TUT-17 à TUT-23 — Technologies, réseau, stockage, déploiement, sécurité** | Les contraintes, familles d'options et métriques sont recensées dans le dossier d'architecture et le journal d'arbitrages. | Les choix ne se déduisent pas d'une brochure : ils doivent être départagés par un même scénario d'essai sur l'environnement cible. Java reste obligatoire pour la programmation réseau. |
| **TUT-24 — Charge** | 16 patients constituent un scénario de test initial étayé par les vues multi-patients de centrales existantes et par un exemple documenté de réanimation de 16 lits [H04, H05, H08, H137]. | Le nombre final de services, de postes et d'utilisateurs simultanés, ainsi que la charge maximale réellement tenue. |
| **TUT-25 — Performances** | Les métriques latence, débit, pertes, doublons, reprise et coût de stockage sont déjà définies dans DEC-01 à DEC-12. | Les valeurs cibles doivent être mesurées sur le système de l'équipe ; aucune capacité constructeur ne permet de déduire la latence de notre application. |
| **TUT-26 à TUT-28 — Livrables, barème et validation** | L'échéance du 8 janvier 2027 et le besoin de préparer une démonstration et un rapport sont consignés comme contexte. | Format exact, barème, date/durée de soutenance et disponibilité du tuteur/professionnels : seules les consignes de l'enseignant peuvent les confirmer. |

## 7. Ordre de travail recommandé à partir de cette référence

Pour avancer sans demander une validation à chaque détail :

1. **Stabiliser TUT-07 à TUT-09** : retenir un profil de données de démonstration et quelques enregistrements réellement lisibles, sans choisir de seuil clinique.
2. **Fermer TUT-10 à TUT-14** au niveau logiciel : qualité, cycle de vie des alarmes, report simulé et transfert inter-centrales, en gardant les responsabilités médicales hors des hypothèses non sourcées.
3. **Réduire TUT-15/TUT-16** au contexte patient nécessaire au monitorage et à l'identification de démonstration.
4. **Départager TUT-17 à TUT-25 par expériences** avec un même scénario représentatif, plutôt que choisir une technologie à l'intuition.
5. **Garder TUT-26 à TUT-28 explicitement en attente du professeur** ; aucune recherche externe ne peut remplacer ses consignes.

Le jeu de données de référence V1 est maintenant versionné dans [data/reference-v1](../../../../data/reference-v1/README.md). Il comprend le parcours de mouvements MIMIC MAP-01, deux fixtures de mesures synthétiques distinctes (six lits mappés et seize flux virtuels), les événements techniques, un manifeste de provenance et des scripts de régénération/inspection. L'étape suivante est d'inspecter localement les pistes de `vitals_00008.vital`, puis de fixer le scénario commun utilisé pour les essais techniques.
