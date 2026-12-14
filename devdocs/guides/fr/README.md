<!-- source: 224a1c60d88c -->
# Guides de programmation

Chaque guide est court en prose et long en code. Lisez-les dans l'ordre la première fois : chacun s'appuie sur les
précédents. Les noms renvoient à la [référence de la bibliothèque](../../reference/README.md).

## navkit : le cœur de l'application

1. [Vue d'ensemble](01-overview.md) -- les trois couches, le dépôt, une première application
2. [La boucle d'événements](02-event-loop.md) -- une seule boucle asyncio, lots, effets, trames, tâches et threads
3. [Widgets](03-widgets.md) -- géométrie, dessin, focus, saisie, l'arbre des widgets et son cycle de vie
4. [Valeurs réactives](04-reactive.md) -- `reactive`, `computed`, `effect` et les liaisons
5. [Événements, commandes et touches](05-events-commands-keys.md) -- émettre des événements, commandes, tables de
   touches, la barre des touches
6. [Feuilles de style](06-stylesheets.md) -- `.nss`, la cascade, les parties et les propriétés de style

## navml : le balisage et la bibliothèque de widgets

7. [Le langage `.nml`](07-nml-syntax.md) -- un document du début à la fin
8. [Composants](08-components.md) -- moitiés en balisage et en Python, `navml build`, mixins
9. [Boîtes de dialogue et contrôles](09-dialogs-and-controls.md) -- construire une boîte de dialogue, l'exécuter,
   lire sa réponse
10. [Fenêtres et menus](10-windows-and-menus.md) -- le bureau, les fenêtres, la barre de menus, les menus contextuels
11. [Les widgets depuis Python](11-widgets-from-python.md) -- créer, modifier, lier, retirer et fermer dans le code
12. [La base de données](12-database.md) -- modèles, requêtes et documents de modèle
13. [Traduction et texte de droite à gauche](13-i18n.md) -- `tr`, catalogues, dessiner le texte sans casser le bidi

La [vitrine des widgets](widgets/README.md) consacre une page à chaque widget partagé : une image, le balisage, la même
chose en Python, ses propriétés et ses touches.

## Navigator : le gestionnaire de fichiers

14. [Navigator de l'intérieur](14-navigator-app.md) -- l'application, les panneaux, les commandes, les réglages, les
    opérations sur les fichiers, les lecteurs
15. [Écrire un plugin](15-plugins.md) -- un plugin, de `plugin.toml` à une commande enregistrée
16. [Tests](16-testing.md) -- exécuter une application sans écran (headless) et vérifier son état
17. [Étendre l'éditeur et la visionneuse](17-editor-extensions.md) -- les extensions de l'éditeur et leurs marques, les
    commandes sur l'éditeur, les volets à côté du texte, le rendu comme le fait F3
