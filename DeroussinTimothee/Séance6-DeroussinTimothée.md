# Rapport de séance 6 – Projet bras robotique autonome

| | |
|---|---|
| **Date** | Vendredi 4 décembre 2026 (après-midi) |
| **Durée** | 4 heures |

## Objectif de la séance

L'objectif de cette séance était de passer l'oral, de lancer les premières impressions. Et d'installer le système pour la Raspberry Pi.

## Partie 1 : modification du passage des câbles

Lors de l'oral, Frédéric et Christian Peter nous ont fait remarquer qu'avec le passage prévu le matin, le câble risquait d'être sectionné lors de la rotation du plateau. J'ai donc repris le bâti et le plateau tournant.

Le bâti est maintenant composé d'une couronne extérieure, sur laquelle se fixe le roulement, et d'un logement central cylindrique dans lequel le moteur s'encastre, avec de gros congés pour que le câble glisse dessus.

<img src="images/bati_v4.png" alt="Nouveau bâti – dessus" width="50%">
<img src="images/bati_v4_dessous.png" alt="Nouveau bâti – dessous" width="50%">

*Figures 1 et 2 : nouvelle version du bâti*

### Plateau tournant

Sur le plateau tournant, j'ai modifié le passage du câble, avec des congés pour ne pas sectionner le câble et en le plaçant éloigné du logement du moteur du bâti, comme ceci il risque moins de toucher le moteur. Le logement du moteur prend maintenant la forme d'un caisson dans lequel le moteur vient se placer.

<img src="images/plateau_v3.png" alt="Plateau tournant modifié" width="50%">

*Figure 3 : plateau tournant modifié*

## Partie 2 : assemblage complet du robot

J'ai ensuite réalisé l'assemblage complet du robot, avec la base modifiée ainsi que l'avant-bras et la pince conçus par mon camarade. On y retrouve le principe de pince à deux roues dentées imaginé lors de la séance 3.

<img src="images/assemblage_complet.png" alt="Assemblage complet du robot" width="70%">

*Figure 4 : assemblage complet du robot*

Cet assemblage permet de vérifier que toutes les pièces s'agencent correctement avant de lancer les impressions.

## Partie 3 : lancement des impressions

J'ai préparé et lancé l'impression du nouveau bâti, ainsi que d'une pièce du bras conçue par mon camarade.

<img src="images/impression.png" alt="Préparation de l'impression" width="50%">

*Figure 5 : bâti et pièce du bras préparés dans le slicer avant impression*

## Partie 4 : préparation de la Raspberry Pi

Enfin, j'ai téléchargé Raspberry Pi Imager, puis j'ai installé le système d'exploitation sur la carte microSD de la Raspberry Pi.

<img src="images/raspberry_imager0.png" alt="Raspberry Pi Imager" width="50%">

*Figure 6 : écriture et vérification du système sur la carte microSD avec Raspberry Pi Imager*

## Bilan et suite

Le passage des câbles a été repensé pour ne pas les abîmer lors de la rotation. L'assemblage complet du robot est réalisé, et les premières pièces sont en cours d'impression. Et le système d'exploitation de la Raspberry Pi à été installé. 

La prochaine étape sera de vérifier les pièces imprimées sur les composants réels, puis de commencer la programmation des moteurs.
