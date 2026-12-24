# Normes, réglementations et recommandations

**Version :** 0.1  
**Date de référence :** 18 novembre 2026  
**Périmètre :** monitorage hospitalier et logiciel de monitorage hospitalier simulé.  
**Statut :** cartographie documentaire, pas une déclaration de conformité.

## Objectif

Identifier les normes techniques, textes réglementaires, référentiels français et recommandations qui permettent d'étudier un système de monitorage hospitalier, puis déterminer lesquels sont pertinents pour le projet académique de monitorage hospitalier simulé.

## Documents

1. [Registre des normes et textes applicables](01-registre-normes-et-reglementation.md) — standards matériels, logiciel, sécurité, interopérabilité, droit européen et cadre français.
2. [Recommandations de conception et d'organisation](02-recommandations.md) — ce que les sources disent de la surveillance, des alarmes, de la cybersécurité, de la continuité et de l'ergonomie.
3. [Couverture intégrale du projet](03-couverture-integrale-du-projet.md) — tous les points à traiter, les preuves disponibles, les questions ouvertes et les travaux à produire.
4. [Checklist avant conception](04-checklist-avant-conception.md) — livrables nécessaires avant de commencer le développement.

**Actualité réglementaire :** le projet de loi français de transposition NIS2 a été adopté en première lecture par l'Assemblée nationale le 17 novembre 2026. Il n'est pas encore promulgué au 18 novembre 2026 ; le statut doit être revérifié avant toute conclusion juridique.

## Règles d'interprétation

- Une **réglementation** est juridiquement obligatoire lorsque son champ d'application est rempli.
- Une **norme** est un document technique. Elle n'est pas automatiquement obligatoire dans tout projet ; son rôle dépend du texte réglementaire, de son harmonisation, du produit et du marché visé.
- Un **référentiel national** peut comprendre des exigences opposables, des règles d'interopérabilité ou des guides selon le document concerné.
- Une **recommandation** oriente les pratiques, mais ne remplace pas la réglementation ni le jugement des professionnels.
- Un projet de monitorage hospitalier simulé qui utilise des données entièrement synthétiques et n'est pas destiné à un usage médical réel n'a pas automatiquement les mêmes obligations qu'un moniteur ou un logiciel médical commercialisé.

## Décision de périmètre actuelle

L'utilisateur a confirmé le monitorage hospitalier. Le projet est en phase de réalisation : les technologies et l'architecture de l'application sont décrites dans [medical-monitoring](https://github.com/Hicha-m/medical-monitoring). Aucune norme de conformité n'est choisie.

Le projet vise un système logiciel de monitorage hospitalier à destination de simulation et de développement académique ; son éventuelle finalité d'utilisation clinique n'est pas établie. Il ne doit pas être raccordé à un patient, à un dispositif médical réel ou à un SIH en production sans autorisation, analyse de risques, validation clinique et clarification réglementaire. La qualification éventuelle au titre du MDR dépend de la finalité prévue et des fonctions effectivement développées.
## Contexte pour une reprise autonome

**Rôle :** cartographier les textes, normes, référentiels et recommandations susceptibles d'être pertinents pour le domaine étudié.  
**À lire :** [README du dossier hospitalier](../README.md), puis le registre et les recommandations utiles à la tâche.  
**Limite :** la présence d'une norme dans ce dossier ne signifie pas qu'elle est automatiquement obligatoire pour ce projet. Ne pas conclure à une conformité juridique ou réglementaire. Vérifier la version en vigueur et le champ d'application avant tout usage.
