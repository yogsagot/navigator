# Réglages

*Options > Réglages* rassemble tous les réglages sur quinze pages. `Ctrl+PgUp` et `Ctrl+PgDn` changent de page ;
les entrées sous *Options > Configuration* et *Options > Gestionnaire de fichiers* ouvrent la boîte sur leur propre
page. Laisser la souris sur une option indique ce qu'elle fait.

*OK* applique aussitôt les modifications et les écrit dans `navigator.ini`. *Annuler* les abandonne.

![La boîte Réglages sur sa page Confirmations, avec les onglets des pages en haut](shots/settings.svg)

## Système

![La boîte Réglages sur sa page Système : les options, le répertoire temporaire, la conduite en cas d'échec imprévu, le signalement des blocages et l'accès root](shots/settings-system.svg)

- *Éditeur interne* et *Visionneuse interne* : `F4` et `F3` utilisent l'éditeur et la visionneuse de Navigator.
  Désactivées, ils lancent le programme indiqué dans `$EDITOR` et `$PAGER`.
- *Presse-papiers du système* : copier vers le presse-papiers du bureau et coller depuis celui-ci. Désactivé,
  Navigator garde son propre presse-papiers.
- *Afficher les fichiers cachés* : un nouveau panneau affiche les fichiers cachés. `Ctrl+H` bascule un seul panneau.
- *Sync après copie* : chaque fichier copié est écrit jusque sur le disque avant d'être considéré comme terminé.
- *Terminal interne* : `Ctrl+O` affiche la console à l'intérieur de Navigator. Désactivé, le terminal entier est
  confié au shell.
- *Fenêtres de commande agrandies* et *Fenêtres de commande modales* : comment s'ouvre une commande lancée dans sa
  propre fenêtre.
- *Répertoire temporaire* : l'emplacement des fichiers temporaires. Vide signifie `$TMPDIR`.
- *Échecs imprévus* : une erreur imprévue affiche soit un message avec ses détails, soit quitte Navigator en les
  imprimant.
- *Signaler un blocage après* : combien de secondes Navigator peut cesser de répondre avant que la raison soit
  écrite dans `errors.log`.
- *Accès root* : comment une étape refusée faute de permission peut être refaite en tant que root : avec `sudo`,
  avec `pkexec`, ou jamais.
- *Root ouvert en inactivité* : pendant combien de minutes l'accès root reste ouvert après sa dernière utilisation.
  Voir [Travailler en tant que root](as-root.md).

## Démarrage

![La boîte Réglages sur sa page Démarrage : les options de démarrage et d'arrêt](shots/settings-startup.svg)

- *Lancer le menu utilisateur* : le menu utilisateur (`F2`) s'ouvre au démarrage de Navigator.
- *Effacer l'historique* : les entrées d'historique non épinglées sont supprimées à chaque démarrage.
- *Quitter après une heure d'inactivité* : Navigator se ferme après une heure sans touche ni clic.
- *Enregistrer le bureau auto.* : les fenêtres sont enregistrées quand vous quittez et rétablies au démarrage
  suivant.
- *Conserver le répertoire* : le panneau actif garde son répertoire après une commande, et dans un bureau restauré.

## Interface

![La boîte Réglages sur sa page Interface : les options de l'écran, la taille de l'historique et le délai des infobulles, ainsi que la langue, les couleurs, les glyphes, les marques, le sens, les onglets et la barre des fenêtres](shots/settings-interface.svg)

- *Horloge*, *Masquer la barre de menus*, *Masquer la ligne d'état* : l'horloge dans la barre de menus, la barre de
  menus elle-même jusqu'à `F10`, et la barre des touches sur la dernière ligne.
- *ESC pour l'écran utilisateur* : `Esc` sur une ligne de commande vide affiche la console jusqu'à la touche
  suivante.
- *Masquer la ligne de commande* et *Masquage auto de la ligne de commande* : masquer la ligne de commande toujours,
  ou tant qu'elle est vide.
- *Curseur bloc en Ins* : un curseur en bloc sur la ligne de commande.
- *Position de l'éditeur* et *Position visionneuse* : un fichier se rouvre dans la fenêtre, et à l'endroit, où il
  avait été laissé.
- *Historique des fichiers édités*, *Historique des fichiers vus*, *Hist. répertoires* : tenir les listes
  qu'affichent `Alt+PgUp`, `Alt+PgDn` et `Alt+Backspace`.
- *Historique* : combien d'entrées garde chaque liste d'historique.
- *Délai infobulle (ms)* : combien de temps la souris doit rester immobile avant qu'une infobulle apparaisse ; 0
  pour aucune.
- *Langue* : la langue des libellés et des messages.
- *Couleurs* : combien de couleurs envoyer au terminal.
- *Glyphes* : quels caractères la police du terminal est censée posséder : ASCII simple, Unicode, ou les icônes
  d'une Nerd Font.
- *Atténuer l'arrière-plan* : ce qui se trouve derrière une boîte de dialogue est peint en atténué.
- *Marques* : comment sont dessinés les cases à cocher et les boutons radio.
- *Sens du texte* : de gauche à droite, de droite à gauche, ou selon le sens de lecture de la langue.
- *Onglets* : où cette boîte affiche ses onglets.
- *Barre fenêtres* : si les fenêtres ouvertes sont listées dans la barre de menus, par numéro ou avec leur titre.

## Confirmations

Chaque case fait demander confirmation à Navigator avant l'action : supprimer un fichier, en supprimer plusieurs,
supprimer un répertoire non vide, supprimer des fichiers en lecture seule, créer un répertoire nommé par une copie,
un glisser-déposer, quitter, enregistrer dans l'éditeur, supprimer un signet, et fermer une fenêtre de commande
dont la commande tourne encore.

## Économiseurs

![La boîte Réglages sur sa page Économiseurs : les économiseurs d'écran sélectionnés et disponibles, et le délai avant qu'un se lance](shots/settings-savers.svg)

Un économiseur d'écran prend possession de l'écran après un temps sans touche ni clic.

- Les économiseurs *Sélectionnés* se relaient. *Ajouter* en fait passer un depuis *Disponibles*, et *Retirer*
  l'enlève.
- *Heure* est le temps d'attente, ou *Jamais*.
- *La souris lance l'économiseur* : amener le pointeur dans le coin supérieur droit lance aussitôt un économiseur ;
  tant qu'il est dans le coin inférieur droit, aucun ne se lance.

## Pays

![La boîte Réglages sur sa page Pays : le format de date, l'heure, le premier jour de la semaine, le calendrier et un exemple](shots/settings-country.svg)

- *Format de date* : l'ordre dans lequel les dates sont écrites, ou *Personnalisé* avec le format écrit en toutes
  lettres sur la ligne *Format personnel*.
- *Heure* : une horloge sur 12 ou sur 24 heures.
- *Semaine dès le* : le premier jour de la semaine dans les calendriers.
- *Système de calendrier* et *Vue du calendrier* : quel calendrier affiche la fenêtre Calendrier, et s'il se tient
  à côté du calendrier grégorien.

*Exemple* montre une date et une heure écrites selon les choix faits.

## Éditeur/Visionneuse

![La boîte Réglages sur sa page Éditeur/Visionneuse : les options de l'éditeur, celles de la visionneuse, les marges, la taille de tabulation, le type de fin de ligne et l'encodage de repli](shots/settings-editor-viewer.svg)

Ce avec quoi démarre une nouvelle fenêtre d'éditeur ou de visionneuse. La plupart des options de l'éditeur peuvent
être changées pour une seule fenêtre depuis son menu *Options*.

Options de l'éditeur :

- *Créer des sauvegardes* : enregistrer avec `F2` conserve l'ancien fichier sous le nom `NAME.bak`.
- *Backspace désindente* : `Backspace` dans les blancs de début de ligne revient au retrait d'une ligne au-dessus.
- *Auto-parenthèses* : taper `(`, `{` ou `[` tape aussi son partenaire.
- *Auto-indentation* : `Enter` met la nouvelle ligne au même retrait que celle du dessus.
- *Retour auto* et *Justifier au retour* : une ligne tapée au-delà de la marge droite est coupée, et la ligne
  laissée derrière est élargie jusqu'à la marge.
- *Blocs verticaux* : les blocs sont marqués par colonnes.
- *Remplissage optimal* : les blancs qui atteignent un taquet de tabulation sont écrits sous forme de tabulation.
- *Surligner la ligne* et *Surligner la colonne* : la ligne et la colonne du curseur sont mises en évidence.
- *Blocs persistants* : le bloc reste marqué quand le curseur se déplace. *Écraser les blocs*, avec cette option
  désactivée : la frappe et le collage remplacent le bloc.
- *Bloquer le fichier* : l'éditeur pose sur son fichier un verrou visible des autres programmes.
- *Touche Tab insère des tabs* : `Tab` insère un caractère de tabulation, pas des espaces.
- *Numéros de ligne* : les lignes sont numérotées sur la gauche.
- *Serveur de langage* : un nouvel éditeur ouvre son texte auprès du [serveur de langage](editor.md#serveurs-de-langage)
  que `lsp.ini` désigne pour lui. Désactivé par défaut, puisqu'il lance un programme.
- *Barre d'options* : le cadre inférieur affiche les options de la fenêtre, et un clic en bascule une.

Options de la visionneuse : *Mode hexa* ouvre les fichiers en hexadécimal, *Retour à la ligne* coupe les longues
lignes, et *Barre d'options* fonctionne comme celle de l'éditeur.

- *Marge gauche*, *Marge droite*, *Paragraphe* : les marges pour la
  [mise en forme des paragraphes](editor.md#marges).
- *Taille de tabulation* : la largeur d'une tabulation.
- *Type de fin de ligne* : la fin de ligne donnée à un nouveau fichier.
- *Encodage hors UTF-8* : l'encodage dans lequel l'éditeur lit un fichier qui n'est pas en UTF-8.

## Types de vue

![La boîte Réglages sur sa page Types de vue : chaque sorte de fichier que F3 affiche de façon particulière, avec une case pour l'activer et ses masques de fichiers](shots/settings-viewer-types.svg)

Quels fichiers `F3` affiche autrement que comme leur texte : Markdown, reStructuredText et HTML comme une page, PDF
comme son texte, les images comme des images, CSV et TSV comme un tableau, et les fichiers structurés (JSON, YAML,
TOML, XML) comme une arborescence. Chacun a une case pour l'activer et une ligne de
[masques de fichiers](panels.md#masques-de-fichiers) indiquant à quels fichiers il s'applique. *Bases SQLite* est le masque
des fichiers à ouvrir comme base de données.

## Panneaux de fichiers

![La boîte Réglages sur sa page Panneaux : le comportement et les options d'affichage des panneaux, le bouton droit, et la mémorisation des réglages des répertoires](shots/settings-file-manager.svg)

Comportement :

- *Changement auto de répertoire* : le panneau suit le curseur dans l'arborescence d'à côté.
- *Glisser-dé-poser des colonnes* : les fichiers peuvent être tirés hors d'un panneau avec la souris.
- *Bip après copie* : la sonnerie du terminal retentit à la fin d'une copie.
- *ENTER ouvre les archives* : `Enter` sur une archive y entre comme dans un répertoire.
- *ENTER monte les images disque* : `Enter` sur un fichier `.iso` ou `.img` le monte et l'ouvre.
- *SPACE (dé)sélectionne*, *DEL supprime le(s) fichier(s)*, *BS - répertoire parent* : ces touches agissent sur le
  panneau tant que la ligne de commande est vide.
- *Utiliser les touches ←/→* : les flèches, `Home` et `End` éditent une ligne de commande qui contient du texte.
  Désactivé, elles le font avec `Shift`.
- *Rafraîchir les panneaux auto.* : un panneau relit son répertoire quand celui-ci change sur le disque.
- *F8 met à la corbeille* : `F8` déplace les fichiers vers la Corbeille au lieu de les supprimer.
- *Autres fichiers vers le bureau* : `Enter` sur un fichier pour lequel aucun programme n'est défini l'ouvre dans
  l'application du bureau.
- *Revenir à la place du curseur* : revenir dans un répertoire remet le curseur là où il avait été laissé.
- *Largeur colonnes Miller* : la largeur d'une colonne dans la vue Miller.

Affichage :

- *Titres de colonnes* : une ligne d'en-tête au-dessus des colonnes.
- *Séparateur info* : une ligne au-dessus des totaux sous la liste.
- *Caractère de marque* et *Marque* : un fichier marqué est signalé par un signe, et lequel.
- *Ligne de cible des liens* : une ligne sous le panneau indique où pointe un lien symbolique.
- *Indicateurs d'options* : le cadre inférieur affiche les options du panneau, et un clic en bascule une.
- *État Git* : dans un arbre de travail git, l'état de chaque fichier, et la branche dans le titre.

*Bouton droit* choisit ce que fait le bouton droit de la souris dans un panneau : ouvrir le menu contextuel, ou
marquer des fichiers. *Mémoriser réglages des répertoires* choisit quels répertoires gardent leurs propres ordre de
tri, vue, colonnes et masque de fichiers.

## Panneau d'infos

![La boîte Réglages sur sa page Panneau d'infos : les lignes qu'affiche le panneau d'informations, toutes cochées](shots/settings-drive-info.svg)

Quelles lignes affiche le panneau d'informations (`Ctrl+L`) : le nom du répertoire, ses totaux, le fichier sous le
curseur, les détails multimédia, la taille du volume, son espace libre et son étiquette, la mémoire de la machine,
et le fichier d'informations du répertoire.

## Panneaux par défaut

![La boîte Réglages sur sa page Panneaux par défaut : l'ordre de tri, les lignes sous la liste, le panneau gauche et le mode du panneau](shots/settings-panel-defaults.svg)

Comment démarrent les panneaux d'un nouveau gestionnaire de fichiers.

- *Trier par* et *Ordre inversé* : l'ordre dans lequel les fichiers sont listés.
- *Taille des répertoires* : la taille de chaque répertoire est calculée et affichée.
- *Fichier courant*, *Fichiers sélectionnés*, *Totaux*, *Espace libre* : les lignes sous la liste.
- *Colorer les fichiers* : les fichiers sont colorés selon leur type.
- *Exécutables d'abord* et *Archives d'abord* : ces fichiers sont listés avant les autres.
- *Panneau gauche du nouveau gestionnaire* : un panneau de fichiers, le panneau d'informations, une arborescence, ou
  rien.
- *Mode panneau* : la vue simple, détaillée ou en liste.

## Colonnes

![La boîte Réglages sur sa page Colonnes : les colonnes pour le disque, pour une recherche de fichiers et pour une archive](shots/settings-column-defaults.svg)

Quelles colonnes un panneau affiche dans sa vue détaillée, réglées à part pour trois sortes de listes. `Alt+K` les
change pour un seul panneau ; voir [Réglage des colonnes](panels.md#réglage-des-colonnes).

- *Disque* : un répertoire sur le disque ou sur un serveur. Les colonnes sont *Taille*, *Attributs*, *Liens*
  (combien de noms porte le fichier), *Propriétaire* et *Date*.
- *Recherche* : la liste dont [Rechercher des fichiers](panels.md#rechercher-des-fichiers) remplit un panneau. Les mêmes colonnes.
- *Archives* : à l'intérieur d'une archive. *Taille originale*, *Taille compressée*, *Taux* (à quel point il a été
  compressé), *Attributs*, *Propriétaire* et *Date*.

## Coloration

![La boîte Réglages sur sa page Coloration : les masques de fichiers des cinq groupes que colorent les panneaux](shots/settings-highlight-groups.svg)

Les [masques de fichiers](panels.md#masques-de-fichiers) des cinq groupes que colorent les panneaux : *Images*, *Audio et
vidéo*, *Documents*, *Code source* et *Fichiers temp.* Un fichier qui correspond au masque d'un groupe est listé
dans la couleur de ce groupe tant que *Colorer les fichiers* est coché pour le panneau. Les couleurs elles-mêmes
sont celles du thème, modifiées sous *Options > Couleurs* ([Couleurs](customizing.md#couleurs)).

Ces groupes colorent les noms dans les panneaux ; les couleurs que prend le texte d'un fichier dans la visionneuse
et dans l'éditeur se règlent dans `highlight.ini` ([Coloration syntaxique](editor.md#coloration-syntaxique)).

## Communications

![La boîte Réglages sur sa page Communications : les délais des connexions, les fichiers récupérés, l'intégration au bureau, les options ssh et les notifications](shots/settings-remote.svg)

- *Maintenir le lien toutes les* : à quelle fréquence un message est envoyé pour garder ouverte une connexion à un
  serveur.
- *Délai de connexion* : combien de temps attendre la réponse d'un serveur.
- *Fermer si inactive après* : combien de temps une connexion inutilisée reste ouverte.
- *Chercher modifs toutes les* : à quelle fréquence le répertoire d'un serveur est vérifié pour y trouver des
  modifications.
- *Un fichier modifié par un programme est renvoyé* : si un tel fichier est téléversé à nouveau : après
  confirmation, toujours, ou jamais.
- *Intégration au bureau* : les services de quel bureau sont utilisés pour les volumes, les connexions et
  l'ouverture des fichiers.
- *Options ssh du shell distant* : des mots ajoutés à la commande `ssh` de chaque shell distant.
- *Prévenir quand une longue opération finit sans surveillance* : comment le bureau est averti qu'une longue
  opération s'est terminée pendant que le terminal était à l'arrière-plan.

## Outils

![La boîte Réglages sur sa page Outils : les fichiers d'identité de age, et la fréquence de lecture de la liste des processus, des services et du moniteur système](shots/settings-tools.svg)

- *Fichiers d'identité age* : les fichiers de clés avec lesquels `age` déchiffre.
- *Processus : lire toutes les*, *Services : lire toutes les*, *Moniteur : lire toutes les* : à quelle fréquence
  ces fenêtres se rafraîchissent.
- *Gestionnaire de services* : avec quel gestionnaire de services dialogue la fenêtre Services.
- *Lignes de journal pour F3* : quelle part du journal d'un service `F3` ouvre d'abord.
