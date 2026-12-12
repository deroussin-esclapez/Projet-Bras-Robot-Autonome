# Rapport de séance 7 – Projet bras robotique autonome

| | |
|---|---|
| **Date** | Vendredi 11 décembre 2026 |
| **Durée** | 4 heures |

## Objectif de la séance

L'objectif de cette séance était de mettre en route la Raspberry Pi 5 et de faire tourner un servomoteur depuis la Raspberry Pi.

## Partie 1 : préparation des pièces imprimées

J'ai récupéré les pièces lancées à l'impression lors de la séance précédente. J'ai retiré les supports d'impression, qui se sont très mal détachés pour le bâti.

## Partie 2 : mise en route de la Raspberry Pi 5

### Réinstallation du système

J'ai réinstallé Raspberry Pi OS 64 bits sur la carte microSD avec Raspberry Pi Imager car il y avait un problème avec le réseau wifi enregistré précédemment. J'ai profité du temps de l'écriture pour aller poncer le bâti. J'ai configuré un accès SSH. Cela permet de piloter la Raspberry Pi depuis mon ordinateur.


### Configuration

Une fois connecté en SSH depuis l'ordinateur, j'ai :

- mis à jour le système ;
- activé le bus I2C, qui servira pour le capteur de distance ;
- installé OpenCV, pour la future détection de la balle par sa couleur ;
- récupéré notre dépôt GitHub sur la Raspberry Pi et créé un dossier `code/` ;
- créé un environnement virtuel Python.

### Ajout d'un réseau

Avant de partir j'ai enregistré le partage de connexion de mon téléphone comme second réseau Wi-Fi, pour pouvoir utiliser la Raspberry Pi en dehors de la salle.

## Partie 3 : premier test d'un servomoteur

Nos servomoteurs fonctionnent en 7,4 V. Pour ce premier test, j'ai utilisé une alimentation de la salle réglée à 7 V, avec une limite de courant à 2 A pour protéger le montage.

<img src="images/seance6_alim_labo.png" alt="Alimentation" width="50%">

*Figure 1 : alimentation de laboratoire utilisée pour le test*

J'ai réalisé le montage. Au repos, l'alimentation affiche environ 18 mA, ce qui confirme qu'il n'y a pas de court-circuit.

<img src="images/seance6_montage_moteur.png" alt="Montage du moteur et de la carte URT-2" width="50%">

*Figure 2 : montage du servomoteur avec la carte URT-2*

### Programme de test

J'ai écrit un programme Python avec Claude (`code/test_moteur.py`). Il recherche les moteurs présents sur le bus, lit la position actuelle du moteur et effectue un petit aller-retour d'environ ±17°, puis revient à la position de départ.

<img src="images/seance6_test_moteur.png" alt="résultat du test moteur" width="100%">

*Figure 3 : résultat du test moteur*


## Bilan et suite

J'ai récupéré les pièces imprimées, la Raspberry Pi 5 est configurée et un premier servomoteur a pu être commandé depuis la Raspberry Pi.

La prochaine séance aura pour objectifs de commander les quatre moteurs, d'utiliser notre alimentation pour alimenter les moteurs, et de commencer à réfléchir à la cinématique inverse afin de déterminer le mouvement à faire pour atteindre une position donnée.
