# Exigences et traçabilité vers les tests (étape 1)

**Statut : proposition, à valider par Hicham, Omar et Nawfel.** Version 0.1, 23 décembre 2026.

Les fonctionnalités et leurs critères viennent du [cahier de décisions](../analyse/monitorage-hospitalier/13-pilotage-projet/01-questionnaire-tuteur.md). L'état est celui de [medical-monitoring](https://github.com/Hicha-m/medical-monitoring) le 23 décembre 2026. Les noms de tests renvoient à ce dépôt ; « parcours » est `e2e/parcours.js`, joué dans un vrai navigateur.

| Id | Priorité | Cas | État | Preuve | Ce qui manque |
|---|---|---|---|---|---|
| F-01 Séjour | obligatoire | CU-01, CU-08 | fait | `RegistreSejoursTest`, `ContratSejours` | création par message du SIH simulé, pas par un écran |
| F-02 Affectation au lit | obligatoire | CU-01 | partiel | `RegistreSejoursTest.unNouveauPatientDansUnLitOccupeClotLAncienSejour` | le critère demande d'**empêcher** deux patients sur un lit ; l'application clôt l'ancien séjour |
| F-03 Moniteur et patient | obligatoire | CU-02 | fait | DEV-02, DEV-06 | pas d'objet « session » distinct du séjour |
| F-04 État des moniteurs | obligatoire | CU-05 | partiel | DEV-04, `RolesTest.revocationDepuisLaPage` | pas de liste disponible, associé, connecté, déconnecté, en panne |
| F-05 Réception réseau | obligatoire | CU-03 | fait | DEV-01, `TlsMutuelTest` | |
| F-06 Valeurs en direct | obligatoire | CU-03 | fait | parcours 3 et 10 | |
| F-07 Courbes physiologiques | souhaitée | CU-03 | absent | | tendances seulement, pas d'ECG ni de PPG |
| F-08 Historique | obligatoire | CU-09 | fait | DEV-08, parcours 17 | |
| F-09 Alarmes physiologiques | obligatoire | CU-04 | fait | `MoteurAlertesTest`, `FaussesAlertesTest`, parcours 7 | seuils non validés par un professionnel |
| F-10 Alarmes techniques | obligatoire | CU-05 | fait | DEV-04, DEV-07 | |
| F-11 Envoi aux centrales | obligatoire | CU-04 | partiel | parcours 7 et 9 | une seule centrale, pas de supervision transversale |
| F-12 Acquittement | obligatoire | CU-04 | fait | DEV-05, `ServeurWebTest.acquittementPartageEtTrace` | |
| F-13 Silence temporaire | souhaitée | CU-04 | partiel | | le son d'un écran se coupe 2 min ; pas de silence par alarme |
| F-14 Escalade | souhaitée | CU-04 | fait | `EscaladeTest`, parcours 8 | |
| F-15 Plannings et relèves | hors périmètre | | | | |
| F-16 Transfert | obligatoire | CU-06 | partiel | DEV-06, parcours 14 bis | fait entre lits d'une même centrale, pas entre deux centrales |
| F-17 États dégradés | obligatoire | CU-05 | fait | DEV-07, DEV-08, parcours 14 et 16 | perte entre centrales sans objet tant qu'il n'y en a qu'une |
| F-18 Historique et audit | obligatoire | CU-09, CU-10 | fait | DEV-08, DEV-09, parcours 15 | |
| F-19 Droits | obligatoire | CU-10 | partiel | DEV-09, `RolesTest` | pas de limite par service, pas de supervision ni de biomédical |
| F-20 Scénarios rejouables | souhaitée | tous | fait | DEV-10, `MoteurScenariosTest` | |
| F-21 Export | souhaitée | CU-09 | partiel | `ServiceInteropTest`, parcours 10 | FHIR et HL7 v2 ; ni CSV ni PDF |
| F-22 Profils | souhaitée | CU-07 | partiel | `RolesTest`, parcours 11 bis et 11 ter | profils de seuils, pas de profils d'appareils |

**Bilan des 15 obligatoires : 10 faites, 5 partielles (F-02, F-04, F-11, F-16, F-19).** F-11, F-16 et F-19 ont la même cause : une seule centrale existe.
