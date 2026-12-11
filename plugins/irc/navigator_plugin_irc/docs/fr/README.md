# Client IRC

![La fenêtre d'un réseau IRC : un onglet pour son état, un pour chaque canal et chaque discussion privée, les lignes d'un canal avec ses membres à côté, et la ligne de saisie](shots/irc-channel.svg)

Le client IRC parle IRC comme le fait mIRC : une fenêtre par réseau, avec un onglet pour l'état du réseau et un pour
chaque canal et chaque conversation privée (une *discussion privée*, la *query* d'IRC). Les membres d'un canal sont
listés à côté de ses lignes, et ce qui est tapé dans la ligne du bas est dit dans l'onglet affiché, ou exécuté si
c'est une `/command`. *Utilitaires > Plugins > Client IRC* propose :

| Entrée | Action |
|---|---|
| *Connecter...* | Un réseau conservé, ou un serveur saisi (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) avec le pseudo à prendre |
| *Réseaux...* | Les réseaux conservés : leurs serveurs, pseudos, mots de passe et les canaux qu'ils rejoignent |
| *Transferts* | Les fichiers reçus et envoyés par DCC, où en est chacun ou comment il s'est terminé |

Un réseau déjà ouvert est ramené au premier plan au lieu d'être ouvert une deuxième fois. Un serveur saisi sans port
est joint en TLS sur 6697 ; `+` devant un port demande TLS sur celui-ci, et 6697 et 7000 l'ont toujours.

## La fenêtre IRC

Les onglets sont sur la ligne du haut : d'abord l'état du réseau, puis les canaux et les discussions privées dans
l'ordre où ils ont été ouverts. Un onglet contenant du nouveau est marqué ; un canal où le client n'est plus est
affiché entre crochets. La ligne sous les onglets est le sujet du canal, ou, dans l'état, le serveur et son lag.

| Touche | Effet |
|---|---|
| `Enter` | Dire ce qui est tapé, ou exécuter la `/command` |
| `Up`, `Down` | Ce qui a été tapé auparavant dans cet onglet |
| `Tab` | Compléter le mot avant le curseur : un pseudo (ceux qui ont parlé en dernier d'abord ; en début de ligne suivi de `: `), un `#channel` ou une `/command`. `Tab` à nouveau propose le suivant |
| `PgUp`, `PgDn` | Faire défiler les lignes ; une fois remonté, ce qui arrive est compté en bas à droite |
| `Ctrl+End` | Revenir à la ligne la plus récente |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | L'onglet suivant, le précédent |
| `Alt+1`...`Alt+9` | L'onglet de ce numéro |
| `Ctrl+W` | Fermer l'onglet : un canal est quitté, une discussion privée oubliée ; sur l'état, la fenêtre est fermée |

Chaque onglet garde ce qui y a été tapé à moitié. Le menu *IRC* de la fenêtre contient *Rejoindre...*, *Discussion
privée...*, *Pseudo...*, *Absent*, *Liste des canaux*, les onglets, *Discuter avec le pseudo* et *Whois du pseudo*
pour le pseudo sous le curseur de la liste, *Reconnecter*, *Déconnecter* et *Fermer* ; `Enter` sur un pseudo de la
liste ouvre une discussion privée avec lui. Fermer une fenêtre connectée demande d'abord confirmation, puis quitte le
réseau avec le message de départ.

Une ligne qui ne commence pas par `/` est dite dans l'onglet. Les commandes ci-dessous sont celles du client ; toute
autre est envoyée au serveur telle qu'elle est tapée (`/knock #channel` devient `KNOCK #channel`), et `//text` dit le
texte, barre oblique comprise.

| Commande | Effet |
|---|---|
| `/join #channel [key]` | Rejoindre un canal (le `#` peut être omis) ; plusieurs séparés par des virgules |
| `/part [#channel] [reason]` | Quitter le canal |
| `/msg nick text`, `/query nick [text]` | Dire quelque chose en privé ; `/query` ouvre son onglet |
| `/me text` | Une action : *\* me fait coucou* |
| `/notice target text`, `/ctcp nick command` | Une notice, une requête CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Changer de pseudo |
| `/topic [text]` | Afficher ou définir le sujet du canal |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Expulser, bannir (un pseudo devient `nick!*@*`), les deux |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Donner ou retirer `@` et `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Les modes ; une invitation |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Qui est quelqu'un ; qui est dans un canal ; les canaux du serveur |
| `/away [text]`, `/back` | Absent avec un message, et de retour |
| `/dcc send nick [file]`, `/dcc chat nick` | Un fichier envoyé, une discussion proposée (voir *DCC* plus bas) |
| `/clear`, `/close` | Vider l'onglet (ici, pas son journal) ; le fermer |
| `/quit [reason]` | Quitter le réseau ; la fenêtre reste |
| `/raw line` | Envoyer une ligne au serveur telle quelle |

Le gras et les couleurs envoyés par les autres sont affichés comme mIRC les affiche (le réglage *Couleurs mIRC* les
désactive). Pour en envoyer, tapez `%B` pour le gras, `%C` suivi d'un numéro de couleur pour la couleur (`%C4red`),
`%I` pour l'italique, `%U` pour le souligné, `%R` pour l'inversé, `%O` pour tout arrêter, et `%%` pour un signe pour
cent : `Ctrl+B` et `Ctrl+K` sont des touches de Navigator lui-même.

Une ligne qui cite le pseudo, ou l'un des *Mots en évidence*, est une mise en évidence : elle est peinte comme telle,
son onglet est marqué, la sonnerie du terminal retentit, et tant que le terminal n'est pas au premier plan, une
notification du bureau la signale. Un message privé compte comme une mise en évidence.

## Réseaux

*Réseaux...* liste les réseaux conservés, dans `networks.toml` dans le répertoire de données du plugin
(`~/.local/share/navigator/plugin-data/irc/`). *Ajouter...* et *Modifier...* ouvrent un réseau :

- *Serveurs* : essayés tour à tour, séparés par des virgules, écrits comme *Connecter...* les accepte.
- *Pseudo* et *Pseudos alternatifs* : le pseudo pris, et ceux essayés lorsqu'il est déjà pris (puis le pseudo suivi
  de `_`). Laissé vide, le pseudo est celui du réglage *Pseudo*.
- *Nom d'utilisateur*, *Nom réel* : ce que montre `WHOIS`.
- *SASL* : l'identification auprès des services du réseau avant de rejoindre quoi que ce soit -- *PLAIN* avec le
  *Compte* (sinon le pseudo) et son mot de passe, ou *EXTERNAL* avec le *Certificat* client (un fichier PEM avec sa
  clé, que TLS présente aussi).
- Les mots de passe *Serveur*, *SASL* et *NickServ* : conservés dans le trousseau du bureau, jamais dans le fichier.
  Sans trousseau, rien n'est conservé, et les mots de passe SASL et NickServ sont demandés à la connexion au réseau.
- *Rejoindre auto.* : les canaux rejoints une fois connecté, séparés par des virgules ; `#channel key` pour un canal
  protégé par une clé.
- *Commandes* : tapées une fois connecté, avant de rejoindre : `/mode me +x; /msg HostServ ON`, séparées par un `;`.
- *S'identifier auprès de NickServ* : `IDENTIFY` envoyé à NickServ une fois connecté, pour un réseau sans SASL.
- *Connecter au démarrage* : connexion au démarrage de Navigator (avec le réglage *Connecter au démarrage* activé).

Une connexion qui tombe est rétablie, après une attente qui s'allonge à chaque fois, et les canaux rejoints sont
rejoints à nouveau. Un serveur silencieux pendant deux minutes se voit demander s'il est là ; silencieux deux minutes
de plus, il est quitté et la connexion est refaite. Ce qui est envoyé part au rythme du serveur, si bien qu'un long
collage n'est pas pris pour du flood.

*Options > Enregistrer le bureau* conserve la fenêtre de chaque réseau et ses onglets : charger le bureau reconnecte
et rejoint de nouveau les canaux.

## Journaux

Les lignes de chaque onglet sont écrites dans `logs/NETWORK/TAB/YYYY-MM-DD.log` dans le répertoire de données du
plugin, en texte brut, une ligne chacune -- `12:00:05 <ada> morning all` --, que `F3` affiche. Quand un onglet est
rouvert, ses dernières lignes sont relues depuis ses journaux, au-dessus d'une ligne *Lignes du journal*. *Journal
par onglet* désactive les journaux.

## DCC

DCC envoie des fichiers, et des discussions, directement entre deux clients, sans passer par le serveur.

- Un fichier proposé fait l'objet d'une question, avec son nom et sa taille. Accepté, il va dans le *Répertoire de
  télécharg.* -- sinon dans le répertoire de téléchargement du bureau, sinon dans `downloads` dans le répertoire de
  données du plugin --, sous un nom à lui quand un fichier de ce nom s'y trouve déjà ; quand un fichier plus court de
  ce nom s'y trouve, la suite en est demandée.
- `/dcc send nick file`, ou *Envoyer par IRC DCC...* sur un fichier dans le menu contextuel d'un panneau, propose un
  fichier ; `/dcc send nick` seul demande lequel, en proposant d'abord le fichier sous le curseur du panneau.
- `/dcc chat nick`, ou une discussion proposée et acceptée, ouvre un onglet nommé `=nick`, où ce qui est tapé va
  directement à l'autre.
- *Transferts* liste chaque transfert : reçu (`<-`) ou envoyé (`->`), combien, à quelle vitesse, ou comment il s'est
  terminé. `Del` annule celui sous le curseur.

Derrière un routeur, l'autre client doit pouvoir joindre celui-ci : réglez les *Ports DCC* (`5000-5010`) et
redirigez-les vers cet ordinateur, et l'*Adresse DCC* sur l'adresse que voit l'extérieur.

## Réglages

*Options > Réglages > Client IRC* contient le *Pseudo* et le *Nom réel* par défaut, le *Message de départ*, les *Mots
en évidence* (séparés par des virgules), la façon d'afficher l'heure de chaque ligne (*Heure affichée*, comme
`%H:%M` ; vide pour aucune), le nombre de lignes que garde chaque onglet, et les interrupteurs : *Couleurs mIRC*,
*Bip sur mise en évidence*, *Notifier sur mise en év.*, *Journal par onglet* et *Connecter au démarrage* ; et pour
DCC, le *Répertoire de télécharg.*, les *Ports DCC* et l'*Adresse DCC*.
