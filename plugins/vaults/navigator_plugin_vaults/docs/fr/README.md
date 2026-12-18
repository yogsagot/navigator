# Coffres

Le plugin de coffres ouvre des coffres chiffrés dans un panneau : vous donnez le mot de passe, et le panneau montre les fichiers du coffre, déchiffrés, pour travailler avec eux comme dans n'importe quel répertoire. Verrouiller le coffre le referme.

| Type | Ce qu'est un coffre | Nécessite |
|---|---|---|
| gocryptfs | Un répertoire contenant `gocryptfs.conf` | `gocryptfs` et FUSE |
| CryFS | Un répertoire contenant `cryfs.config` | `cryfs` et FUSE |
| VeraCrypt | Un fichier de volume, `.hc` (ou `.tc` de TrueCrypt) | `veracrypt`, et le droit de monter (demandé par sudo) |

Un type dont le programme n'est pas installé indique quoi installer.

## Ouvrir un coffre

- `Enter` sur le `gocryptfs.conf` ou le `cryfs.config` d'un coffre, ou sur un volume VeraCrypt.
- `Disque > Plugins > Coffres chiffrés > Ouvrir un coffre...` : le coffre sous le curseur, ou le répertoire de coffre où se trouve le panneau.
- *Ouvrir un coffre...* dans le menu contextuel (sous *Plugins*) d'un coffre.

Le mot de passe est demandé dans une boîte (à nouveau, s'il était faux) et transmis à l'outil en privé : il n'apparaît jamais sur une ligne de commande que d'autres utilisateurs pourraient voir. Le coffre est ouvert dans un répertoire privé de Navigator, et le panneau s'y rend. Les coffres ouverts sont listés dans la boîte d'`Alt+F1`/`Alt+F2`.

## Verrouiller le coffre

`Disque > Plugins > Coffres chiffrés > Verrouiller le coffre` verrouille le coffre où se trouve le panneau (ou demande lequel, quand plusieurs sont ouverts), et *Tout verrouiller* les verrouille tous. Chaque panneau qui s'y trouve retourne d'abord au répertoire qui contient le coffre, pour que rien ne le garde ouvert ; un coffre encore occupé un instant est réessayé.

Quand Navigator se ferme, les coffres qu'il a ouverts sont verrouillés. Un coffre resté ouvert par une session qui ne s'est pas terminée normalement est remis en ordre au démarrage suivant.

## Réglages

Dans `navigator.ini`, sous `[plugin_vaults]` :

| Réglage | Ce qu'il fait |
|---|---|
| `enter_opens_vault` | `Enter` sur le fichier de configuration ou le volume d'un coffre ouvre le coffre (activé au départ) ; désactivé, `Enter` l'ouvre comme n'importe quel fichier |
| `lock_on_exit` | Verrouille les coffres ouverts quand Navigator se ferme (activé au départ) |
