# Travailler en tant que root

Lorsqu'une opération sur votre disque est refusée faute de permission, Navigator peut la refaire en tant que root.
Il demande votre mot de passe via `sudo`, ou laisse `pkexec` le demander. Le mot de passe n'est pas conservé, mais
l'accès root reste ouvert quelques minutes après sa dernière opération, et se ferme lorsque Navigator se termine.

## La question Comme root

Lorsqu'une copie, un déplacement, une suppression, un renommage, la création d'un répertoire ou d'un lien, la
modification des attributs, l'enregistrement dans l'éditeur ou la lecture d'un fichier est refusé, le message
propose *Comme root* : à côté de *Ignorer* et *Annuler* lorsqu'il reste d'autres fichiers à traiter, comme lors
d'une copie ou d'une suppression, et à côté de *Annuler* seul sinon. Choisissez-le, donnez votre mot de passe, et
l'opération est refaite en tant que root -- de même que chaque opération suivante de la même action, sans nouvelle
question.

Entrer dans un répertoire que vous n'avez pas le droit de lire pose la même question. Si vous y répondez, le panneau
liste le répertoire en tant que root : son chemin est affiché sous la forme `root:///chemin`, et la copie, la
suppression, la visualisation, l'édition et le reste y fonctionnent comme partout ailleurs. Les commandes qui
s'exécuteraient sous votre identité plutôt qu'en tant que root, comme *Vers panneau* et *Afficher les liens
physiques*, y sont grisées. Remonter dans un répertoire que vous pouvez lire ramène le panneau sur le disque.

## Accès root

*Utilitaires > Élever l'accès root* demande le mot de passe une fois et garde l'accès root ouvert : jusqu'à sa
fermeture, un répertoire que vous ne pouvez pas lire s'ouvre en tant que root sans question, et la
[console](console.md) exécute un shell root qui suit le panneau. Tant qu'il est ouvert, *ROOT* est affiché dans la
barre de menus à côté de l'horloge, et dans la barre des touches lorsque la barre de menus est masquée ou que la
console est affichée.

*Utilitaires > Fermer l'accès root* -- la même entrée, renommée tant que l'accès root est ouvert -- ou un clic sur
*ROOT* le ferme : les panneaux qui naviguaient en tant que root reviennent sur le disque, et la console
revient à votre propre shell.

L'accès root se ferme aussi de lui-même après être resté inutilisé un certain temps, et toujours lorsque Navigator
se termine.

## Réglages

À la page [Système](settings.md#système) des réglages :

- *Accès root* choisit comment devenir root : *Auto* utilise `sudo`, sinon `pkexec` ; *sudo* et *pkexec* utilisent
  celui-là ; *Ne jamais proposer* désactive la fonction. Avec *Ne jamais proposer*, ou si aucun des deux programmes
  n'est installé, rien ne propose *Comme root*.
- *Root ouvert en inactivité* est le nombre de minutes pendant lesquelles l'accès root reste ouvert après sa
  dernière opération. Avec `0`, il se ferme dès que chaque action se termine.

Si Navigator est déjà exécuté en tant que root, rien n'est proposé : chaque opération est faite par root.
