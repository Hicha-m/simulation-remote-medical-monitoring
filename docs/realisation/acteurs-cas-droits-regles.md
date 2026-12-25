# Acteurs, cas d'utilisation, droits et règles métier (étape 1)

**Statut : proposition, à valider par Hicham, Omar et Nawfel.** Rien ici n'est une décision. Version 0.2, 25 décembre 2026.

Sources : [cahier de décisions](../analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md) (TUT-01 à TUT-06, F-01 à F-22), [consignes DEV](../consignes/DEV.md) et comportement observé de l'application [medical-monitoring](https://github.com/Hicha-m/medical-monitoring).

## 1. Acteurs

| Acteur | Rôle dans le système | Dans l'application aujourd'hui |
|---|---|---|
| Infirmier ou infirmière | Surveille, acquitte | rôle « infirmier » |
| Médecin | Surveille, acquitte, règle les seuils, exporte | rôle « médecin », un seul niveau (TUT-06 en cite trois) |
| Personnel de centrale locale | Suit tous les lits d'un service | pas de rôle propre ; chaque écran peut se filtrer par service |
| Superviseur transversal | Suit plusieurs services | absent |
| Biomédical | Suit les équipements, sans acquittement clinique | absent ; une partie est faite par l'administrateur |
| Administrateur technique | Comptes, appareils, journal d'audit | rôle « administrateur », ne voit aucun patient |
| SIH simulé | Admissions, transferts, sorties | certificat dédié |
| Moniteur simulé | Envoie les mesures | un certificat par appareil |

## 2. Cas d'utilisation

| Id | Acteur | Déclencheur et précondition | Déroulement nominal | Erreurs à traiter | Résultat attendu |
|---|---|---|---|---|---|
| CU-01 Admission | SIH | un lit libre | le séjour est créé avec service, chambre, lit et moniteur | lit déjà occupé, message rejoué, base en panne | patient visible avec ses seuils |
| CU-02 Associer un moniteur | SIH | séjour en cours | le moniteur désigné parle pour ce patient | appareil inconnu, révoqué, ou affecté ailleurs | une seule source par patient |
| CU-03 Surveiller | infirmier, médecin | connecté | valeurs, tendances et heure de la dernière mesure en direct | signal absent, mesure en retard, doublon, écran déconnecté | une donnée périmée n'est jamais montrée comme actuelle |
| CU-04 Traiter une alarme | infirmier, médecin | alarme active | lecture, acquittement tracé, l'alarme reste active tant que la cause dure | non acquittée (rappel puis médecin), droit insuffisant | fermeture seulement au retour à la normale |
| CU-05 Traiter un incident technique | infirmier | plus de mesure | état « signal perdu », distinct d'une alarme physiologique | coupure longue, moniteur en panne | reprise sans mélange, coupure visible dans l'historique |
| CU-06 Transférer | SIH | séjour en cours, lit libre | nouvelle place, alarmes et historique suivent | ancien moniteur encore actif, alarme ouverte | parcours conservé |
| CU-07 Régler les seuils | médecin | patient ou service choisi | réglage contrôlé, enregistré, tracé | valeur incohérente, base en panne | tous les écrans suivent |
| CU-08 Sortie | SIH | séjour en cours | clôture, alarmes fermées, historique gardé | message perdu | le lit est libre, le bilan reste lisible |
| CU-09 Consulter l'historique | infirmier, médecin | patient présent ou sorti | mesures, alarmes et parcours sur une période | période sans donnée | un trou reste un trou, jamais un zéro |
| CU-10 Administrer | administrateur | connecté | comptes, révocation d'un appareil, lecture du journal | tentative d'accès à un patient | refus tracé |
| CU-11 Relève | infirmier | alarmes ouvertes | non défini | non défini | **ouvert** : F-15 est hors périmètre, TUT-14 n'a pas de réponse |

## 3. Matrice de droits

« Oui » et « non » décrivent l'application, vérifiée route par route (`RolesTest`). La dernière colonne montre ce que TUT-06 demande en plus.

| Action | Infirmier | Médecin | Administrateur | Écart avec TUT-06 |
|---|---|---|---|---|
| Consulter les patients | oui | oui | non | pas de limite au service ni à la prise en charge |
| Acquitter une alarme | oui | oui | non | aucun |
| Régler les seuils | non | oui | non | interne, praticien et chef de service ne sont pas distingués |
| Exporter un dossier | non | oui | non | aucun |
| Affecter patient, lit, moniteur | non | non | non | fait par le SIH simulé seulement |
| Gérer comptes et appareils, lire l'audit | non | non | oui | le biomédical n'a pas de rôle |
| Voir plusieurs services | oui | oui | non | aucun droit par service, supervision transversale absente |

## 4. Règles logicielles

Elles ne disent rien de la conduite médicale.

| Id | Règle | Vérifiée par |
|---|---|---|
| RM-01 | Une mesure vient d'un appareil authentifié, et seul l'appareil affecté parle pour un patient admis | DEV-02, DEV-06 |
| RM-02 | Une mesure plus ancienne ne remplace pas une mesure plus récente | DEV-03 |
| RM-03 | Un doublon est reconnu, compté et ignoré | DEV-03 |
| RM-04 | Une donnée absente n'est jamais convertie en zéro | DEV-04 |
| RM-05 | Une perte de signal n'est pas une alarme physiologique | DEV-04, DEV-07 |
| RM-06 | Acquitter n'est pas résoudre | DEV-05 |
| RM-07 | Un transfert garde le séjour, les alarmes ouvertes et les places précédentes | DEV-06 |
| RM-08 | Les droits sont vérifiés par le serveur, et un refus est tracé | DEV-09 |
| RM-09 | L'heure de mesure, l'heure de réception et l'heure d'écriture restent distinctes | **non respectée** : seule l'heure de mesure est enregistrée |
| RM-10 | Un lit ne peut pas avoir deux patients | `RegistreSejoursTest.unDeuxiemePatientEstRefuseSurUnLitOccupe` : la deuxième admission attend que le lit soit libéré |

## 5. Règles médicales

Aucun seuil n'est proposé ici. Ceux de l'application viennent surtout de fiches-ide.fr et de NEWS2, avec des adaptations par pathologie dont l'origine est donnée une par une ([seuils.md](https://github.com/Hicha-m/medical-monitoring/blob/main/docs/seuils.md)) : source, adaptation ou choix de l'équipe. Ils n'ont été validés par **aucun professionnel de santé**. TUT-07 (paramètres) et TUT-11 (origine et validation des seuils) restent ouverts.
