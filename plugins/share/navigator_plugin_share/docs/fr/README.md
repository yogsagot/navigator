# Partage web

Le plugin de partage web envoie des fichiers à un téléphone, une tablette ou un autre ordinateur du même réseau, sans câble, sans cloud et sans application : Navigator propose les fichiers sur une page web temporaire, et l'autre appareil l'ouvre en scannant un code QR.

## Partager

Sélectionnez des fichiers (et des répertoires) et choisissez `Utilitaires > Plugins > Partage web...`, ou *Partager sur le réseau...* dans le menu contextuel (sous *Plugins*). Une fenêtre s'ouvre avec :

- un code QR : scannez-le avec l'appareil photo du téléphone pour ouvrir la page ;
- l'adresse, à saisir dans le navigateur d'un autre ordinateur (*Copier l'adresse* la met dans le presse-papiers) ;
- le nombre de téléchargements, dans le titre et à côté de l'adresse.

La page liste ce qui est partagé : chaque fichier à télécharger, chaque répertoire sous forme de zip de son contenu et, s'il y en a plus d'un, le tout en un seul zip. Fermez la fenêtre, ou appuyez sur *Fin du partage*, pour mettre fin au partage ; il prend fin aussi quand Navigator se ferme. Vous pouvez continuer à travailler dans Navigator pendant le partage.

## Ce qu'il faut savoir sur la sécurité

- L'adresse contient un code aléatoire. Un appareil qui ne l'a pas — ou qui en a un faux — reçoit *not found*, et rien d'autre n'est jamais proposé : seulement ce que vous avez sélectionné, jamais d'autres fichiers de l'ordinateur. Un lien dans un répertoire partagé qui mène hors de celui-ci est laissé hors de son zip.
- Le partage se fait sur le réseau local uniquement, et ne dure que tant que sa fenêtre est ouverte.
- La page est en HTTP simple, pas en HTTPS : toute personne du même réseau qui voit l'adresse pourrait récupérer les fichiers. Ne partagez que sur un réseau de confiance (chez vous, pas sur le Wi-Fi d'un café).
- Un pare-feu sur cet ordinateur peut bloquer les autres appareils : autorisez le port indiqué dans l'adresse, ou fixez un port (voir plus bas) et autorisez celui-là.

## Recevoir des fichiers

Avec `allow_upload` activé, la page propose aussi *Send files here* (Envoyer des fichiers ici) : les fichiers envoyés depuis le téléphone arrivent dans le répertoire du panneau, sous leur propre nom (numérotés si le nom est déjà pris), chacun dans la limite de taille. Désactivé au départ.

## Réglages

Dans `navigator.ini`, sous `[plugin_share]` :

| Réglage | Ce qu'il fait |
|---|---|
| `allow_upload` | La page accepte les fichiers qu'on lui envoie (désactivé au départ) |
| `max_upload_mib` | Le plus gros fichier qui peut être envoyé, en MiB (2048) |
| `address` | L'adresse sur laquelle partager ; vide, l'adresse de cet ordinateur sur le réseau local |
| `port` | Le port ; 0 (au départ), n'importe lequel de libre |

Le code QR nécessite le paquet Python `segno` ; sans lui, la fenêtre n'affiche que l'adresse.
