# Paquets

Le plugin packages vous dit de quel paquet installé vient un fichier, et vous permet de parcourir ce que chaque paquet a installé. Il lit la base de données de paquets du système lui-même : celle de dpkg sur Debian et Ubuntu, celle de pacman sur Arch, celle de rpm sur Fedora et openSUSE.

## La colonne Paquet

La boîte *Réglage des colonnes* (`Alt+K`) propose une colonne *Paquet* pour la vue détaillée, désactivée au départ : le paquet qui a installé chaque fichier. Les fichiers qu'aucun paquet n'a installés, et les répertoires que plusieurs paquets partagent, n'affichent rien. `Alt+B` (ordre de tri) propose *par paquet*.

La première fois que la colonne est affichée, la base de paquets est lue en arrière-plan, ce qui prend quelques secondes sur un système comptant beaucoup de paquets ; la colonne se remplit une fois la lecture terminée. Elle n'est relue qu'après l'installation ou la suppression de paquets.

## Paquet de ce fichier

*Paquet de ce fichier* dans le menu contextuel d'un fichier (sous *Plugins*) indique quel paquet l'a installé, avec sa version, et propose de lister tous les fichiers de ce paquet sous forme de liste de recherche, pour les afficher ou les copier ; `..` ramène au répertoire.

Sur un système où `/bin` est un lien vers `/usr/bin`, un fichier est trouvé quel que soit celui des deux chemins que son paquet a listé.

## Paquets installés

`Utilitaires > Connexion > Paquets installés...`, ou l'adresse `pkg:///`, ouvre un panneau de tous les paquets installés, avec leur taille une fois installés. Dans un paquet se trouvent les fichiers qu'il a installés, dans leurs répertoires, tels qu'ils sont maintenant sur le disque : `F3` en affiche un et `F5` le copie ailleurs. Rien ne peut y être modifié.

Dans ce panneau, *Aller au fichier sur le disque* dans le menu contextuel (sous *Plugins*) emmène le panneau jusqu'au fichier, là où il se trouve réellement.
