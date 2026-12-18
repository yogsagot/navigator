# Répertoires HTTP

Le plugin Répertoires HTTP ouvre dans un panneau la liste de répertoire d'un serveur web : les pages qu'Apache, nginx, lighttpd, Caddy ou `python -m http.server` produisent pour un répertoire, comme le miroir d'une distribution, les téléchargements d'un serveur de compilation ou le dossier partagé d'un collègue. Leurs fichiers sont listés comme ceux d'un répertoire. `F3` en affiche un, `F5` copie des fichiers de là vers l'autre panneau, et `Enter` entre dans un répertoire.

## En ouvrir un

- `Utilitaires > Connexion > Répertoire HTTP...`, ou *Répertoire HTTP...* sous *Lien* dans la boîte `Alt+F1`/`Alt+F2` : tapez
  l'adresse, par exemple `https://mirror.example.org/pub/`.
- Sur la ligne de commande au démarrage : `nav https://mirror.example.org/pub/`.

`Alt+H` (Déconnecter) le ferme, comme toute connexion.

## Ce qui est affiché

Les noms viennent des liens de la page : chaque lien vers quelque chose dans ce répertoire est une entrée, et celui qui se termine par `/` est un répertoire. Les liens vers ailleurs, les liens de tri de la page et son répertoire parent sont laissés de côté. L'heure et la taille sont celles qu'affiche la page. Beaucoup de serveurs arrondissent la taille (`12K`), si bien que les tailles du panneau peuvent être approximatives ; la taille utilisée pour afficher ou copier est la taille exacte du serveur.

`F3` lit un gros fichier morceau par morceau quand le serveur le permet, de sorte qu'un gros fichier s'ouvre aussitôt. Sinon, le fichier est d'abord récupéré en entier. Rien ne peut être écrit : la copie vers le panneau, la suppression, le renommage et la création de répertoires sont grisés.

## Mots de passe

Un serveur qui demande un mot de passe a besoin d'un identifiant dans l'adresse : `https://ann@files.example.org/private/`. Navigator demande alors le mot de passe, et *Enregistrer dans le trousseau* le conserve dans le trousseau du bureau. Il n'est envoyé qu'à ce serveur, et n'est pas transmis là où le serveur redirige.

Préférez les adresses `https://` pour tout ce qui demande un mot de passe : par `http://`, le mot de passe circule en clair.
