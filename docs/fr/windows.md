# Fenêtres

Les gestionnaires de fichiers, les visionneuses, les éditeurs et les outils s'ouvrent chacun dans une fenêtre à
eux sur le bureau. Le menu *Fenêtre* les dispose.

## Travailler avec les fenêtres

| Touche | Action |
|---|---|
| `F9` | Aller à la fenêtre suivante |
| `Shift+F9` | Aller à la fenêtre précédente |
| `Alt+0` | Lister les fenêtres |
| `Alt+Z` | Agrandir la fenêtre à tout le bureau, et revenir |
| `Ctrl+F5` | Déplacer la fenêtre avec les flèches, ou la dimensionner avec `Shift` et les flèches ; `Enter` la garde ainsi, `Esc` la remet en place |
| `Ctrl+F4` | Fermer la fenêtre |

*Fenêtre > Mosaïque* et *Cascade* disposent toutes les fenêtres d'un coup, et *Tout fermer* les ferme toutes. À la
souris, faites glisser une fenêtre par son bord supérieur, dimensionnez-la par son coin inférieur droit, et cliquez
sur une fenêtre pour l'amener au premier plan.

Chaque fenêtre a un numéro, affiché dans la liste des fenêtres.

## Deux vues d'un même texte

*Fenêtre > Nouvelle vue*, ou *Éditeur > Fichier > Nouvelle vue*, ouvre une seconde fenêtre sur le texte de
l'éditeur au premier plan. Les deux affichent le même texte : ce que vous tapez dans l'une apparaît dans l'autre,
et elles partagent un seul historique d'annulation et un seul enregistrement. Chacune a son propre curseur, son
propre défilement et son propre bloc, ce qui permet de travailler à deux endroits d'un long fichier à la fois.

## Opérations en arrière-plan

Une copie, un déplacement ou une suppression peut être envoyé en arrière-plan avec *Arrière-plan* dans sa boîte de
progression. Un pourcentage sur la barre de menus indique alors où il en est, et un `?` qu'il attend une réponse.
*Fenêtre > Opération d'arrière-plan*, ou un clic sur le pourcentage, ramène la boîte de progression ; quand
plusieurs opérations sont en cours, elle les liste d'abord, de la plus ancienne à la plus récente, avec le curseur
sur une qui attend une réponse.

## Enregistrer le bureau

*Options > Enregistrer le bureau* conserve les fenêtres ouvertes : chaque gestionnaire de fichiers avec les
répertoires, les vues et le tri de ses panneaux, chaque éditeur sur son fichier et sa position, chaque visionneuse
sur son fichier et sa position, chaque table sur son enregistrement, la fenêtre d'arborescence, la fenêtre Volumes,
la calculatrice, le calendrier, et l'emplacement de chaque fenêtre. *Options > Charger le bureau* ferme les
fenêtres ouvertes et remet en place celles qui ont été conservées ; le panneau actif reste dans le répertoire où il
se trouve, sauf si *Conserver le répertoire* est coché sur la page [Démarrage](settings.md#démarrage) des réglages.
Si *Enregistrer le bureau auto.* y est coché, le bureau est enregistré quand vous quittez et remis en place au
démarrage suivant ; les répertoires donnés sur la [ligne de commande](command-line.md) l'emportent sur ceux
enregistrés.

## Liste des fenêtres

`Alt+0`, ou *Fenêtre > Liste*, liste les fenêtres ouvertes, celle du premier plan d'abord.

![La boîte Gestionnaire de fenêtres listant quatre fenêtres : un éditeur, une visionneuse, la calculatrice et le gestionnaire de fichiers](shots/window-list.svg)

- *OK*, ou `Enter`, va à la fenêtre sous le curseur.
- Un chiffre va directement à la fenêtre qui porte ce numéro.
- *Fermer* ferme la fenêtre sous le curseur. La liste reste ouverte, ce qui permet d'en fermer plusieurs.
- *Annuler* laisse tout en l'état.

## Palette de commandes

`Alt+Shift+P`, ou *Palette de commandes* dans le menu `≡`, liste toutes les commandes qui s'appliquent là où vous
êtes : les entrées des menus, dont celles de la fenêtre active, et les commandes qu'une touche seule exécute.
Chacune est affichée avec sa touche, et celle qui ne peut pas s'exécuter maintenant est grisée.

![La palette de commandes avec « copy » tapé et les trois commandes qui correspondent](shots/command-palette.svg)

Tapez quelques lettres d'une commande, dans l'ordre, pour réduire la liste. `Enter` exécute la commande sous le
curseur, et `Esc` ferme la liste.
