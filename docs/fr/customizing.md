# Touches et couleurs

## Raccourcis clavier

*Options > Configuration > Raccourcis clavier* change la touche qui fait quoi. Les touches sont listées par
sections, une pour chaque endroit où elles agissent : partout, le gestionnaire de fichiers, l'éditeur, la
visionneuse, les boîtes de dialogue, etc.

![La boîte Raccourcis clavier : les sections à gauche, les commandes de l'une d'elles avec leurs touches, et les boutons à droite](shots/key-bindings.svg)

Choisissez une commande et appuyez sur la touche que vous voulez lui donner.

*Enreg* écrit le jeu entier dans un fichier, et *Charger* en lit un. Navigator est livré avec quatre jeux : le sien
par défaut, et des jeux d'après WordStar, DOS Navigator 1.51 et Emacs.

Les raccourcis sont conservés dans `keybindings.ini` dans le répertoire de configuration. Les touches qui déplacent
le curseur dans les listes et dans le texte sont fixes.

## Couleurs

*Options > Couleurs* change les couleurs du thème utilisé.

![La boîte Couleurs : le groupe du panneau de fichiers choisi, ses éléments, les couleurs de premier plan et d'arrière-plan, les attributs et un échantillon du texte](shots/colors.svg)

- *Groupe* et *Élément* choisissent ce qu'il faut colorer.
- *Premier plan* et *Arrière-plan* choisissent parmi les seize couleurs ; les lignes à côté acceptent n'importe
  quelle couleur, sous forme de nom ou de `#rrggbb`.
- Les cinq cases règlent le gras, l'estompé, l'italique, le souligné et l'inversé. Une case qui affiche `?` laisse
  l'attribut tel que l'élément en hérite.

L'écran suit vos modifications au fur et à mesure. *OK* garde les modifications pour ce thème ; *Annuler* remet
tout en l'état.

*Enregistrer la palette* enregistre les couleurs comme un thème à vous, que `--theme` et *Charger la palette*
trouvent ensuite. *Charger la palette* reprend les couleurs d'un autre thème.

Pour utiliser un autre thème, démarrez Navigator avec `--theme NAME` ; `--list-themes` les nomme.
