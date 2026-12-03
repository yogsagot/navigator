# Connexions

Comment placer un panneau sur un serveur, et comment les connexions que vous utilisez sont conservées. Ce qu'est
chaque type d'emplacement, et les autres façons d'en atteindre un, sont décrits dans [Emplacements autres que le
disque](drives.md).

## Le gestionnaire de connexions

Chaque entrée de *Utilitaires > Connexion*, comme *SSH (SFTP)* (`Alt+F11`), ouvre à gauche les connexions
conservées pour ce protocole et à droite les lignes d'une connexion.

![La boîte Lien SSH : trois connexions enregistrées à gauche, le nom, l'hôte, l'identifiant, le port et le répertoire de la première à droite](shots/link-manager.svg)

- La boîte s'ouvre avec les lignes vides. Remplissez-les et appuyez sur *Connecter* pour une connexion qui n'est
  pas conservée.
- Choisissez une connexion sous *Enregistrés* pour la placer dans les lignes. Un double-clic s'y connecte.
- *Nouveau* crée une connexion conservée, sous un nom que vous pouvez remplacer en tapant. *Enregistrer* conserve
  ce que vous avez modifié ; une connexion modifiée est marquée `*`, et la quitter demande s'il faut l'enregistrer.
  *Supprimer* retire la connexion.
- *Connecter* y envoie le panneau actif. Depuis *Utilitaires > Shell distant*, il ouvre plutôt un shell dans une
  fenêtre.

Les lignes sont celles d'[une connexion](#une-connexion). Chacune se souvient de ce qu'elle contenait auparavant ;
`Down` sur une ligne ouvre son historique.

Le gestionnaire SSH en a trois de plus :

- *Options ssh* sont transmises à `ssh` lorsqu'un shell distant est ouvert.
- *Redirections* définit les [redirections de port](#redirections-de-port) de la connexion.
- *Copier la clé* place l'une de vos clés publiques sur le serveur, afin que les connexions suivantes n'aient pas
  besoin de mot de passe.

*Configurer* dans le gestionnaire rclone exécute `rclone config` pour configurer des distants.

## Une connexion

![La boîte Lien SSH remplie : hôte, identifiant, port, répertoire et nom, et Conserver dans la liste des liens](shots/connect.svg)

| Ligne | Ce que c'est |
|---|---|
| *Hôte* | Le nom ou l'adresse du serveur. Pour SSH, un nom `Host` de `~/.ssh/config` fonctionne, et ce que dit le fichier complète un identifiant et un port laissés vides |
| *Identifiant* | L'utilisateur sous lequel se connecter |
| *Port* | Le port, lorsque ce n'est pas celui habituel du protocole |
| *Répertoire* | L'endroit où le panneau commence sur le serveur |
| *Nom* | Le nom sous lequel la connexion est conservée |

Les lignes diffèrent un peu selon les protocoles : une connexion FTP a *Chiffrer avec TLS*, qui en fait du FTPS, et
un emplacement GVfs/KIO n'a qu'un *Nom* et un *URI*.

*Conserver dans la liste des liens* enregistre la connexion sous son nom, pour s'y reconnecter en une étape.

## Mots de passe et phrases secrètes

Le mot de passe d'un serveur, ou la phrase secrète d'une clé privée, est demandé lorsque la connexion en a besoin.
*Enregistrer dans le trousseau* le mémorise dans le trousseau du bureau, pour qu'il ne soit plus demandé. Cette
option n'est affichée que là où il existe un trousseau pour le conserver.

## Une clé d'hôte inconnue

La première fois que vous vous connectez à un serveur SSH, sa clé d'hôte n'est pas dans `~/.ssh/known_hosts`, et
l'on vous demande s'il faut continuer, comme le demande `ssh`.

![La question Hôte SSH inconnu : l'hôte, le type et l'empreinte de sa clé, et les boutons Accepter, Enregistrer et Annuler](shots/host-key.svg)

- *Accepter* fait confiance à la clé pour cette connexion seulement.
- *Enregistrer* l'écrit aussi dans `~/.ssh/known_hosts`, pour que la question ne soit plus posée.
- *Annuler* ne se connecte pas.

Avant d'accepter, comparez l'empreinte affichée avec celle que vous a fournie l'administrateur du serveur.

## Redirections de port

*Redirections* dans le gestionnaire SSH liste les redirections de port d'une connexion. *Ajouter*, *Modifier* et
*Supprimer* changent la liste, qui est conservée avec la connexion lorsque vous l'enregistrez.

![La boîte Redirections de port : deux redirections locales, une distante et une dynamique SOCKS, avec Ajouter, Modifier et Supprimer](shots/port-forwards.svg)

| Type | Ce qu'il fait |
|---|---|
| *Locale (-L)* | Un port de cette machine mène à la destination, atteinte depuis le serveur |
| *Distante (-R)* | Un port du serveur mène à la destination, atteinte depuis cette machine |
| *Dynamique, SOCKS (-D)* | Un port de cette machine est un proxy SOCKS passant par le serveur |

*Adresse d'écoute* et *Port d'écoute* sont l'extrémité qui attend les connexions, et *Hôte de destination* et *Port
de destination* l'endroit où elles sont envoyées. Une redirection dynamique n'a pas de destination.

## Liens enregistrés

*Utilitaires > Liens enregistrés* liste dans une seule boîte les connexions conservées de tous les protocoles.
*Connecter* ouvre celle sous le curseur, *Modifier* la change, *Ajouter* en crée une nouvelle et *Supprimer* la
retire. Les modifications sont conservées lorsque vous quittez avec *OK*.

![La boîte Liens enregistrés : cinq connexions par SFTP, FTP, SMB et S3, chacune avec son nom, son protocole et son serveur](shots/saved-links.svg)

*Utilitaires > Déconnecter*, `Alt+H`, ferme une connexion ; un panneau qui l'affichait revient sur le disque.
