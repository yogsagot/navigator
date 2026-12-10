# Utilitaires

## Modifier l'environnement

*Utilitaires > Environnement* affiche les variables d'environnement transmises aux programmes lancés depuis
Navigator, et vous permet de les modifier.

![L'Éditeur de variables d'environnement : les variables dans une liste et la valeur de celle qui est sous le curseur](shots/environment.svg)

- *Variables* liste les noms. La valeur de celle qui est sous le curseur figure sur la ligne *Valeur*, où vous pouvez
  la modifier.
- *Renommer* donne un autre nom à la variable.
- *Ajouter* ajoute une nouvelle variable.
- *Supprimer* retire la variable sous le curseur.
- *OK* conserve les modifications ; *Annuler* les abandonne toutes.

Les modifications atteignent les programmes que Navigator lance à partir de ce moment : la visionneuse et l'éditeur
externes, les commandes du menu utilisateur et le shell de la console. Elles durent jusqu'à ce que vous quittiez
Navigator.

## Informations système

*Utilitaires > Informations système* indique ce qu'est la machine : la *Carte mère* et le processeur, les *Disques*,
la *Mémoire*, et sous *Autre* le système, son noyau, le nom de l'hôte et depuis combien de temps elle fonctionne.

![La boîte Informations système : la carte mère, les disques, la mémoire et le système](shots/system-information.svg)

## Calendrier

*Utilitaires > Calendrier* affiche un mois, avec la date du jour marquée. Sous les semaines, le jour sous le curseur
est écrit en toutes lettres dans le format de date des réglages [Pays](settings.md#pays).

![La fenêtre Calendrier affichant janvier 2026](shots/calendar.svg)

| Touche | Effet |
|---|---|
| Flèches | Aller d'un jour à l'autre |
| `PgUp`, `PgDn` | Le mois précédent et le mois suivant |
| `Ctrl+PgUp`, `Ctrl+PgDn` | L'année précédente et l'année suivante |
| `M`, `Y` | Choisir un mois, ou une année, dans une liste |
| `T` | Aller à aujourd'hui ; c'est aussi le bouton *Aller à aujourd'hui* |
| `C` | Basculer entre l'autre calendrier et le grégorien |
| `Esc` | Fermer le calendrier |

Le menu *Calendrier* contient les mêmes commandes, plus deux autres. *Système de calendrier* affiche le mois dans un
autre calendrier, comme l'hébraïque, l'islamique ou le persan. *Vue du calendrier* indique ce qui en est affiché à
côté du mois grégorien : son mois seul, le jour écrit en toutes lettres dans ce calendrier sous le mois grégorien, son
mois avec le jour grégorien écrit en toutes lettres en dessous, ou les deux mois côte à côte.

## Table des caractères

`Ctrl+B`, ou *Utilitaires > Table des caractères*, trouve un caractère et le tape là où se trouve le curseur.

![La boîte Table des caractères : les blocs à gauche, les caractères de Basic Latin, et le nom et les codes de celui qui est choisi](shots/character-table.svg)

- *Chercher* trouve des caractères par leur nom, comme `arrow` ou `euro`.
- La liste de gauche choisit un groupe de caractères, et la ligne en dessous filtre les groupes par nom.
- La grille de droite affiche le groupe. Le caractère sous le curseur est décrit en bas.
- *Insérer* tape le caractère, et *Copier* le met dans le presse-papiers.

Sur un terminal réglé sur les seuls caractères ASCII, la table est la *Table ASCII* de DOS Navigator : 256
caractères, avec le code de celui qui est sous le curseur en décimal et en hexadécimal.

## SmartPad

`Alt+Q`, ou *SmartPad* dans le menu `≡`, ouvre un bloc-notes conservé d'une session à l'autre. À chaque ouverture,
il ajoute à la fin une ligne avec la date et l'heure et place le curseur en dessous, si bien que le bloc-notes se lit
comme un journal. C'est une fenêtre d'[éditeur](editor.md), et elle s'enregistre d'elle-même quand vous la fermez.

## Le menu système

Le menu `≡`, à l'extrémité gauche de la barre de menus, contient ce qui concerne Navigator dans son ensemble.

| Entrée | Effet |
|---|---|
| *À propos* | Affiche la version, la licence et l'auteur |
| *Palette de commandes* | Trouve n'importe quelle [commande](windows.md#palette-de-commandes) par quelques-unes de ses lettres |
| *Rafraîchir l'écran* | Redessine tout l'écran, par-dessus ce qu'un autre programme y a laissé |
| *Veille de l'écran* | Lance l'économiseur d'écran tout de suite |
| *Capture d'écran*, `Shift+Alt+Ins` | Copie un rectangle de l'écran dans le presse-papiers |
| *Écran utilisateur*, `Alt+F5` | Affiche la [console](console.md#la-console) jusqu'à l'appui d'une touche |
| *Fenêtre de sortie*, `Ctrl+O` | Range les fenêtres pour taper dans la console, et les ramène |
| *SmartPad*, `Alt+Q` | Ouvre le [bloc-notes](#smartpad) |
| *Corbeille oui/non* | Affiche ou masque la corbeille sur laquelle on dépose les fichiers pour les supprimer |
| *Jeu*, `Alt+F9` | Ouvre [le jeu](game.md) |

`Alt+X` quitte Navigator. Il demande d'abord ; *Ne plus demander* dans la question, ou *Confirmation pour quitter*
sur la page [Confirmations](settings.md#confirmations), supprime la question.
