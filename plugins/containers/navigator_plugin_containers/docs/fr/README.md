# Conteneurs et Android

Le plugin Conteneurs et Android ouvre dans un panneau les fichiers d'un conteneur Docker ou Podman en cours d'exécution, ou d'un téléphone ou d'une tablette Android : vous pouvez les parcourir, les afficher et les modifier, et copier des fichiers vers l'intérieur et vers l'extérieur avec `F5`. Il y ouvre aussi un shell. Chaque étape lance une commande : `docker exec`, `podman exec` ou `adb shell`, la commande doit donc être installée. Une entrée dont la commande manque est grisée, et son infobulle indique quoi installer.

## Ouvrir un conteneur ou un appareil

`Utilitaires > Connexion > Conteneur Docker...`, *Conteneur Podman...* ou *Appareil Android (adb)...* (aussi sous *Lien* dans la boîte `Alt+F1`/`Alt+F2`) ouvre un gestionnaire de connexions comme celui des autres protocoles. Sous vos connexions enregistrées, il liste ce qui s'y trouve maintenant : les conteneurs en cours d'exécution avec leurs images, ou les appareils branchés avec leurs modèles. Choisissez-en un et appuyez sur *Connecter*. `Ctrl+R` relit la liste, et *Nouveau* conserve celui qui est choisi comme connexion enregistrée.

| Ligne | Ce que c'est |
|---|---|
| *Conteneur* | Le nom ou l'ID du conteneur |
| *Utilisateur* | L'utilisateur sous lequel s'exécuter dans le conteneur (`exec -u`). Vide : l'utilisateur propre du conteneur |
| *Numéro de série* | Le numéro de série de l'appareil, tel que `adb devices` le liste. Un appareil sur le réseau a aussi son port |
| *Répertoire* | Où démarre le panneau. Vide : le répertoire de travail du conteneur, ou `/sdcard` sur un appareil |

Depuis la ligne de commande : `nav docker://web/srv`, `nav podman://box/` ou `nav adb://R58M123ABC/sdcard/DCIM`.

L'appareil doit avoir le débogage USB activé et autorisé pour cet ordinateur. Un appareil qui ne l'a pas encore autorisé est listé comme *unauthorized* ; autorisez-le sur l'appareil, puis réessayez.

## Ce qui fonctionne

L'affichage, la modification, la copie vers l'intérieur et vers l'extérieur, la création de répertoires, le renommage, la suppression, les attributs et les liens fonctionnent tous, comme sur un serveur. Un conteneur a besoin d'un shell (`sh`) et des outils habituels (`ls`, `stat`, `cat`) pour que ses fichiers puissent être lus ; un conteneur construit sans eux ne peut pas être ouvert, ce que Navigator signale. Un conteneur qui s'arrête pendant qu'il est affiché ferme la connexion, et le panneau revient au disque.

## Un shell sur place

`Utilitaires > Shell distant > Conteneur Docker...`, *Conteneur Podman...* ou *Appareil Android (adb)...* choisit un emplacement dans le même gestionnaire de connexions et y ouvre un shell dans une fenêtre : `docker exec -it` avec le shell de connexion de l'utilisateur, ou `adb shell`, dans le répertoire choisi. La fenêtre se ferme quand le shell se termine, et reste ouverte quand la commande elle-même a échoué, afin que vous puissiez lire pourquoi.
