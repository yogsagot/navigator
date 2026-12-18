# Outils PDF

Les outils PDF agissent sur les fichiers PDF sélectionnés dans le panneau : ceux qui sont marqués, ou celui sous le curseur. Ils se trouvent dans `Utilitaires > Plugins > Outils PDF` ; *Faire pivoter les pages* et *Extraire des pages* sont aussi dans le menu contextuel d'un PDF (sous *Plugins*).

Chaque nouveau fichier est placé à côté de l'original, dans le même répertoire, et un fichier existant n'est jamais écrasé : un nom déjà pris reçoit un numéro, comme dans `merged (2).pdf`. La seule exception est *Faire pivoter les pages* avec *Remplacer l'original*. Un fichier est écrit en entier ou pas du tout, et une opération longue affiche sa progression et peut être interrompue.

## Fusionner

`Fusionner...` place les pages des PDF sélectionnés (deux ou plus) les unes après les autres dans un nouveau fichier. La fenêtre les liste dans l'ordre où leurs pages se suivront : déplacez-en un avec *Monter* et *Descendre*, et donnez un nom au nouveau fichier (`merged.pdf` au départ).

## Découper en pages

Chaque page de chaque PDF sélectionné devient un fichier à part : `report.pdf` donne `report-001.pdf`, `report-002.pdf` et ainsi de suite.

## Extraire des pages

Demande quelles pages, puis les écrit, dans l'ordre indiqué, dans un nouveau fichier nommé d'après elles : `report-p1-3,5.pdf`. Les pages s'écrivent comme dans une boîte d'impression : `1-3, 5, 8-` désigne les pages 1 à 3, la page 5 et de la page 8 jusqu'à la fin ; `3,1` place la page 3 avant la page 1.

## Faire pivoter les pages

Demande quelles pages (toutes au départ) et dans quel sens : 90 degrés dans le sens horaire, 180 degrés, ou 90 degrés dans le sens antihoraire. Le résultat va dans `report-rotated.pdf` ou, avec *Remplacer l'original*, à la place du fichier lui-même.

## Chiffrer et déchiffrer

`Chiffrer...` demande un mot de passe deux fois et écrit `report-encrypted.pdf`, qui demande ce mot de passe à l'ouverture. Il utilise AES-256 quand le paquet Python `cryptography` est installé ; sans lui, c'est le RC4, plus faible, qui est utilisé, et vous en êtes averti.

`Déchiffrer...` demande le mot de passe des PDF chiffrés sélectionnés et écrit `report-decrypted.pdf` sans mot de passe.

Un PDF qui exige un mot de passe ne peut être ni fusionné, ni découpé, ni pivoté, et on ne peut pas en extraire de pages : déchiffrez-le d'abord.
