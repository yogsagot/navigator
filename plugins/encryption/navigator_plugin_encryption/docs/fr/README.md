# Chiffrement

*Fichier > Encodage > Chiffrement* chiffre et déchiffre des fichiers avec GnuPG (`gpg`) ou `age`. Un programme qui
n'est pas installé est grisé.

![La boîte Chiffrer des fichiers : le programme, une phrase secrète ou les clés des destinataires, et deux options](shots/encryption.svg)

*Chiffrer* agit sur les fichiers marqués, et sur tout ce que contient un répertoire marqué. Chaque fichier est écrit
à côté de lui-même sous le nom `NAME.gpg` ou `NAME.age`.

- *Programme* est *GnuPG (gpg)* ou *age*.
- *Chiffrer avec* une *Phrase secrète*, tapée deux fois, ou avec les *Clés des destinataires*. Les destinataires
  sont séparés par des espaces : identifiants ou empreintes de clés pour gpg, clés ou fichiers de clés pour age.
  *Clés* choisit parmi les clés de gpg.
- *Texte ASCII (armure)* écrit les fichiers chiffrés sous forme de texte ; gpg les nomme `NAME.asc`.
- *Supprimer les originaux* supprime chaque fichier une fois sa copie chiffrée écrite.

*Déchiffrer* agit sur les fichiers chiffrés marqués, ou sur celui sous le curseur, et réécrit chacun à côté de
lui-même sous son nom sans l'extension. Une phrase secrète n'est demandée que lorsqu'un fichier en a besoin, et une
seule fois pour tous.
