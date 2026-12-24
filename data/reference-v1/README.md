# Jeu de données de référence V1

**Version :** 1.0  
**Créé :** 4 décembre 2026  
**Statut :** fixtures d'analyse et de test ; aucune donnée clinique utilisable en soins.

Ce dossier rassemble un petit jeu de référence reproductible pour préparer les tests d'intégration et de charge du système de monitorage simulé.

Il sépare volontairement quatre catégories de données :

1. **Mouvements de séjour issus de MIMIC-IV Demo 2.2** : quatre lignes de transfert pour un parcours identifié dans le dossier MAP-01. Les identifiants sont déjà dé-identifiés et les dates sont décalées.
2. **Affectations spatiales fictives** : service, chambre et lit cibles venant de la maquette du projet, et non de MIMIC.
3. **Mesures entièrement synthétiques** : valeurs déterministes utilisées pour tester le format, la cadence, l'association patient/appareil et l'ingestion. Elles ne représentent pas des patients réels et ne sont pas des références médicales.
4. **Événements techniques synthétiques** : déconnexion/reconnexion d'un moniteur et interruption/rétablissement d'un lien avec la centrale.

La référence aux signaux physiologiques réels de Barcelona SICU est fournie séparément. Le fichier binaire n'est pas copié dans Git.

## Contenu

| Fichier | Nature | Utilisation |
|---|---|---|
| `mimic/map01_movements.csv` | Extrait de 4 mouvements MIMIC-IV Demo 2.2 + mapping fictif | Admission, transfert entre unités, sortie et conservation des identifiants source. |
| `synthetic/rea_6beds_measurements.csv` | 1 800 observations synthétiques | Test fonctionnel sur les six lits actuellement présents dans la maquette de réanimation. |
| `synthetic/load_16_monitor_measurements.csv` | 4 800 observations synthétiques | Test de charge de 16 flux ; aucun lit physique n'est attribué à ces flux virtuels. |
| `synthetic/device_events.csv` | 5 événements techniques synthétiques | Tester les transitions de connexion d'un appareil et d'une centrale. |
| `synthetic/scenarios.json` | Descriptions et résultats attendus | Manifeste des scénarios exécutables. |
| `barcelona/sample-candidate.json` | Métadonnées publiques de sélection | Référence vers un enregistrement .vital compact à inspecter localement. |
| `manifest.json` | Provenance, licences et limites | Référence de source et conditions d'utilisation. |

## Important : 6 lits physiques ≠ 16 flux de charge

Le fichier `facility-map-v1.json` ne définit que six positions de lit pour `UNIT-REA-ADU` :

- `REA-BED-01` à `REA-BED-06`.

Le scénario `REF-REA-6` utilise exactement ces six lits.

Le scénario `LOAD-16` est une charge artificielle de 16 flux simultanés. Il utilise des identifiants `LOAD-PAT-xxx`, `LOAD-MON-xxx` et `LOAD-SLOT-xxx`. Les colonnes `bed_id` sont volontairement vides : ces slots virtuels n'existent pas dans la maquette et ne doivent pas apparaître sur une carte hospitalière comme des lits réels.

Le repère 16 est cohérent avec les vues multi-patients annoncées par certains fabricants et un cas de réanimation de 16 lits documenté, mais il n'établit pas que notre établissement fictif possède 16 lits ni que toutes les réanimations ont cette capacité.

## Régénérer les fixtures synthétiques

Depuis la racine du dépôt :

```bash
python3 scripts/reference-data/generate_reference_fixtures.py
python3 scripts/reference-data/generate_reference_fixtures.py --check
python3 scripts/reference-data/validate_reference_dataset.py
```

Les scripts ne nécessitent que la bibliothèque standard Python pour les fixtures synthétiques. Le générateur régénère les trois CSV synthétiques avec les mêmes identifiants, valeurs, ordre et séquences. Le validateur contrôle également la cohérence du parcours MIMIC, les six lits présents dans la maquette, l'absence de lit sur les seize flux de charge, les événements techniques et les métadonnées/licences.

### Contrat des observations synthétiques

Les codes de pression systolique et diastolique ne précisent volontairement pas la méthode de mesure. La cadence d'émission d'une observation par seconde est artificielle et sert uniquement à tester le transport ; elle ne signifie pas qu'une pression par brassard est mesurée chaque seconde, ni qu'un moniteur réel publie toutes ces valeurs à cette cadence.

Chaque ligne est une observation paramétrique distincte :

- `scenario_id`, `sequence`, `offset_seconds` ;
- identifiants fictifs du patient et de l'appareil ;
- service, slot virtuel et lit éventuels ;
- code du paramètre, valeur et unité ;
- `quality_status=UNKNOWN` ;
- `provenance=synthetic_load_fixture`.

Les horodatages sont des secondes relatives au scénario, pas des dates réelles. Les valeurs sont déterministes et choisies pour produire des messages variés. Aucun seuil d'alarme, plage normale ou comportement clinique n'est encodé.

**Ces mesures ne doivent pas être utilisées pour :** déterminer des seuils cliniques, entraîner/valider un modèle médical, simuler une détérioration clinique, ni prétendre démontrer la fidélité physiologique du moniteur.

## Inspecter un échantillon de signaux réels Barcelona SICU

Le catalogue PhysioNet recense l'enregistrement `vitals_00008.vital` avec une durée de 1 962,7 secondes (32,7 min), 26 pistes (6 waveform, 20 numériques) et une taille annoncée de 3,05 MB.

Le nom des pistes de cet enregistrement n'a **pas** encore été vérifié localement. Ne pas supposer qu'il contient chacun des signaux souhaités uniquement à partir du nombre total de pistes.

Télécharger seulement cet enregistrement (pas l'archive de 80 GB) :

```bash
mkdir -p data/reference-v1/barcelona
curl -L 'https://physionet.org/files/barcelona-sicu-signals/1.0.0/vitals/vitals_00008.vital' \
  -o data/reference-v1/barcelona/vitals_00008.vital
```

Puis inspecter les pistes réelles :

```bash
python3 -m pip install vitaldb
python3 scripts/reference-data/inspect_barcelona_sample.py \
  --file data/reference-v1/barcelona/vitals_00008.vital
```

Le script écrit `data/reference-v1/barcelona/actual-track-inventory.json`. Il ne crée aucune identité patient, date absolue, association de lit ni valeur manquante. Avant d'exporter des signaux, examiner cette liste et les unités/fréquences décrites dans le README officiel du dataset.

La source Barcelona est anonymisée : les identifiants patients, appareils et lits ainsi que les horodatages absolus ont été retirés. Elle n'est donc pas joignable au patient MIMIC de MAP-01.

## Source MIMIC-IV Demo

Le fichier `mimic/map01_movements.csv` contient uniquement les quatre lignes de `hosp/transfers.csv.gz` pour :

- `subject_id=10019568`
- `hadm_id=28710730`

Les champs `subject_id`, `hadm_id`, `transfer_id`, `eventtype`, `careunit`, `intime` et `outtime` proviennent de MIMIC-IV Demo 2.2. Les champs `target_unit_id`, `target_room_id` et `target_bed_id` sont les affectations de la maquette fictive, déjà documentées dans `mimic-transfer-mapping-v1.json`.

Pour l'événement `discharge`, aucun lit destination n'est créé. Les dates MIMIC sont décalées pour la dé-identification et ne correspondent pas aux dates calendaires réelles des soins.

Cette source ne fournit ni signal physiologique continu natif, ni identifiant de moniteur, ni chambre/lit réel. Aucun rapprochement avec Barcelona n'est effectué.

## Critères de validation des fixtures

| ID | Contrôle | Attendu |
|---|---|---|
| DATA-01 | Régénération des fixtures | Les fichiers produits sont identiques aux CSV versionnés. |
| DATA-02 | Six lits d'intégration | Six identifiants `REA-BED-01..06`, six patients synthétiques, six moniteurs synthétiques. |
| DATA-03 | Charge 16 | Seize patients/moniteurs/slots virtuels, aucune valeur `bed_id`. |
| DATA-04 | Provenance | Toutes les observations synthétiques portent `synthetic_load_fixture`. |
| DATA-05 | Horodatage | Le temps est relatif en secondes ; aucun horodatage clinique absolu n'est fabriqué. |
| DATA-06 | Parcours MIMIC | Quatre transfer_id source conservés, ordre temporel et mapping cible séparé. |
| DATA-07 | Sortie | Le mouvement de sortie ne possède ni unité, ni chambre, ni lit cible. |
| DATA-08 | Événements techniques | Cinq événements connus, explicitement synthétiques et non cliniques ; le moniteur cité existe dans `REF-REA-6`. |
| DATA-09 | Pistes Barcelona | Les pistes sont lues depuis le vrai fichier .vital ; aucune piste n'est supposée présente avant inspection. |
| DATA-10 | Colonnes des CSV | Chaque ligne a autant de colonnes que l'en-tête. |

## Licences et citation

- **MIMIC-IV Demo 2.2** : Open Data Commons Open Database License 1.0 (ODbL). Citer Johnson et al., *MIMIC-IV Clinical Database Demo*, version 2.2, PhysioNet, DOI [10.13026/dp1f-ex47](https://doi.org/10.13026/dp1f-ex47). Les extraits dérivés conservent la référence à la base et sa licence.
- **Barcelona SICU Signals 1.0.0** : Creative Commons Attribution 4.0 International (CC BY 4.0). Citer Marrero Garcia et al., *Continuous high-density physiological signals from a surgical intensive care unit at Hospital Clínic de Barcelona*, version 1.0.0, PhysioNet, DOI [10.13026/hgz9-s056](https://doi.org/10.13026/hgz9-s056). Le fichier .vital n'est pas redistribué dans ce dépôt.
- **Fixtures synthétiques** : produites pour les tests du projet, sans donnée patient source. Voir la licence du dépôt.

## Liens source

- [Barcelona SICU Signals 1.0.0](https://physionet.org/content/barcelona-sicu-signals/1.0.0/)
- [Barcelona README et format .vital](https://physionet.org/content/barcelona-sicu-signals/1.0.0/README.md)
- [MIMIC-IV Demo 2.2](https://physionet.org/content/mimic-iv-demo/2.2/)
- [MIMIC-IV Demo transfers.csv.gz](https://physionet.org/content/mimic-iv-demo/2.2/hosp/transfers.csv.gz)
- [Documentation Python VitalDB](https://vitaldb.net/docs/?documentId=API%2FPython_Library.md)

