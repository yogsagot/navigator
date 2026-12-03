# Copier et coller dans Navigator

Copier et coller dans un programme en terminal est moins simple qu'il n'y paraît. Navigator n'a pas de fenêtre à lui,
il ne peut donc pas parler directement au presse-papiers de votre bureau comme le fait un éditeur graphique. Il a deux
moyens de l'atteindre :

- **Un petit outil de presse-papiers** installé sur votre ordinateur (`xclip` ou `xsel` sous X11, `wl-clipboard` sous
  Wayland). Navigator confie le texte à l'outil, et l'outil le place dans le presse-papiers. C'est le moyen fiable.
- **Votre terminal.** Navigator peut demander au terminal de placer du texte dans le presse-papiers, ou de le relire.
  Certains terminaux le font, d'autres vous demandent d'abord, et d'autres ignorent complètement la demande.

De plus, les terminaux gardent certaines touches pour eux, si bien qu'une touche qui copie dans un terminal peut ne
jamais atteindre Navigator dans un autre. Ce guide explique ce qui fonctionne où, et comment tout régler pour que tout
fonctionne simplement.

## Démarrage rapide

1. **Installez un outil de presse-papiers.** Vérifiez le type de session de bureau que vous utilisez :

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Puis installez l'outil qui lui correspond :

   | Session   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` fonctionne aussi bien que `xclip` ; un seul des deux suffit.

2. **Dans l'éditeur, utilisez Ctrl+C, Ctrl+X et Ctrl+V.** Ces touches fonctionnent dans tous les terminaux essayés
   jusqu'ici.

3. **Si vous utilisez Ghostty**, ajoutez ces lignes à `~/.config/ghostty/config` (ou `config.ghostty`) et redémarrez
   Ghostty :

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

C'est tout ce dont la plupart des gens ont besoin. La suite de ce guide en donne le détail. Vous lancez Navigator sur
un serveur via ssh ? Voir [Sur un serveur distant via ssh](#sur-un-serveur-distant-via-ssh).

## Touches

Les touches dépendent de l'endroit où vous êtes dans Navigator.

### Dans l'éditeur (F4)

| Pour                                       | Appuyez sur                         |
|--------------------------------------------|-------------------------------------|
| Copier                                     | **Ctrl+C**, Ctrl+Ins ou Ctrl+Alt+C  |
| Couper                                     | **Ctrl+X**, Shift+Del ou Ctrl+Alt+X |
| Coller                                     | **Ctrl+V**, Shift+Ins ou Ctrl+Alt+V |
| Supprimer le bloc marqué sans le copier    | Ctrl+Del                            |

Les quatre se trouvent aussi en haut du menu **Éditeur** (dans la barre de menus quand un éditeur est actif).

Copier et Couper agissent sur le bloc marqué. Pour marquer un bloc, maintenez Shift en déplaçant le curseur, ou faites
glisser la souris.

Il y a trois jeux de touches parce qu'aucun jeu ne fonctionne partout :

- **Ctrl+Ins / Shift+Del / Shift+Ins** sont les touches d'origine de DOS Navigator. Certains terminaux gardent Ctrl+Ins
  et Shift+Ins pour eux (voir [Remarques sur les terminaux](#remarques-sur-les-terminaux)).
- **Ctrl+C / Ctrl+X / Ctrl+V** sont les touches qu'utilisent tous les autres programmes.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** sont un jeu de secours, au cas où votre terminal ou votre bureau prendrait
  les deux autres.

> **Vous venez de DOS Navigator ?** Son éditeur utilisait Ctrl+C, Ctrl+X et Ctrl+V pour Page suivante, curseur vers le
> bas et la bascule insertion/refrappe (touches WordStar). Navigator les utilise à la place pour le presse-papiers.
> PgDn, Down et Ins font toujours ces tâches. Les autres touches WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S, etc.) ne
> sont pas non plus attribuées par défaut ; chargez `keybindings_wordstar.ini` depuis Options > Configuration >
> Raccourcis clavier > Charger pour les retrouver, ou `keybindings_dn151.ini` pour avoir aussi les Ctrl+C/X/V de DN.

### Dans les lignes de saisie des boîtes de dialogue et sur la ligne de commande

| Pour   | Appuyez sur                                                                                                    |
|--------|----------------------------------------------------------------------------------------------------------------|
| Copier | Ctrl+Ins : copie la sélection, ou toute la ligne si rien n'est sélectionné. Ctrl+C copie une sélection.        |
| Couper | Shift+Del                                                                                                      |
| Coller | Shift+Ins ou Ctrl+V                                                                                            |

Pour sélectionner du texte dans une ligne, maintenez Shift et déplacez le curseur, ou faites glisser la souris.

Sur la ligne de commande sous les panneaux, **Ctrl+E et Ctrl+X reculent et avancent dans l'historique des commandes**,
donc Ctrl+X n'y coupe pas.

### Dans la console (Ctrl+O)

Sélectionnez du texte en faisant glisser la souris, ou double-cliquez sur un mot. Puis :

| Pour   | Appuyez sur                                                                          |
|--------|--------------------------------------------------------------------------------------|
| Copier | Ctrl+Ins, ou Ctrl+C quand aucun programme ne tourne                                  |
| Coller | La touche de collage propre à votre terminal (en général Ctrl+Shift+V), ou un clic du milieu |

Quand un programme tourne dans la console, Ctrl+C va à ce programme (en général pour l'arrêter), comme on s'y attend.
Le texte que vous collez va lui aussi au programme en cours.

### Autres moyens de copier

- **Calculatrice** : le bouton *Copier* (Classique) et *Calculatrice > Copier* (toutes les faces) placent le résultat
  dans le presse-papiers.
- **Capture d'écran** (Alt+Shift+Ins) : déplacez et dimensionnez la zone avec les flèches et Shift+flèches, puis
  appuyez sur Enter pour copier cette partie de l'écran en texte -- ou tracez la zone à la souris, et elle est copiée
  quand vous relâchez. Esc ou un clic droit sort sans copier.
- **Somme de colonne** (Alt+Ins dans l'éditeur, avec les blocs verticaux activés) : additionne les nombres de la
  colonne marquée et place le total dans le presse-papiers.

## La souris et la sélection primaire

Sous Linux, il y a en réalité deux presse-papiers :

- le **presse-papiers**, rempli par Copier et lu par Coller ;
- la **sélection primaire**, remplie simplement en sélectionnant du texte et collée avec le bouton du milieu de la
  souris.

Navigator suit la même convention. Quand vous faites glisser la souris sur du texte dans l'éditeur, la console ou une
ligne de saisie, il devient la sélection primaire, et un **clic du milieu** colle la sélection primaire. Un **double
clic** sélectionne un mot.

Comme Navigator utilise lui-même la souris, la sélection à la souris propre à votre terminal est hors d'atteinte
pendant que Navigator tourne. Pour l'utiliser quand même (pour sélectionner du texte à la manière du terminal, ou pour
atteindre son menu du clic droit), **maintenez Shift** en faisant glisser ou en cliquant. Cela fonctionne dans la
plupart des terminaux.

## Le collage propre à votre terminal

Votre terminal a sa propre touche de collage, en général **Ctrl+Shift+V**, et une entrée Coller dans son menu. Ce
collage est fait par le terminal : il tape le presse-papiers du bureau dans Navigator comme si vous l'aviez tapé. Il
fonctionne quels que soient les réglages de Navigator et qu'un outil de presse-papiers soit installé ou non.

C'est pourquoi coller du texte copié dans un autre programme peut très bien fonctionner alors que copier *depuis*
Navigator ne fonctionne pas : le premier sens est l'affaire du terminal, le second celle de Navigator.

## Le réglage « Presse-papiers du système »

**Options > Configuration > Réglages système > Presse-papiers du système**

- **Activé** (par défaut) : Copier place le texte dans le presse-papiers de votre bureau, pour que d'autres programmes
  puissent le coller, et Coller lit le presse-papiers du bureau.
- **Désactivé** : Navigator garde un presse-papiers privé, comme le faisait DOS Navigator. Rien de ce que vous copiez
  ne sort de Navigator. Le collage propre à votre terminal (Ctrl+Shift+V) apporte toujours ce que contient le
  presse-papiers du bureau.

Navigator garde toujours sa propre copie de la dernière chose copiée, quel que soit ce réglage.

## Remarques sur les terminaux

Certains terminaux gardent des touches pour eux avant même que Navigator ne les voie, et ils diffèrent quant à
permettre ou non à un programme d'utiliser le presse-papiers.

| Terminal                                  | Garde pour lui                                | Laisse Navigator utiliser le presse-papiers | Que faire                                |
|-------------------------------------------|-----------------------------------------------|---------------------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Copier : oui. Coller : vous demande d'abord | Libérer les touches (ci-dessous)         |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (non modifiable)          | Non                                         | Installer un outil de presse-papiers ; utiliser Ctrl+C/X/V |
| **PyCharm et les autres terminaux JetBrains** | –                                         | Non                                         | Installer un outil de presse-papiers     |

### Ghostty

Par défaut, Ghostty utilise **Ctrl+Ins** pour copier sa propre sélection et **Shift+Ins** pour coller la sélection
primaire, si bien que ces touches n'atteignent jamais Navigator. Il utilise aussi Shift+PgUp, Shift+PgDn, Shift+Home
et Shift+End pour faire défiler, dont l'éditeur a besoin pour marquer du texte. Ajoutez ceci au fichier de
configuration de Ghostty et redémarrez Ghostty (fermez toutes les fenêtres ; un nouvel onglet ne suffit pas) :

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Vous pouvez toujours copier et coller dans Ghostty lui-même avec Ctrl+Shift+C et Ctrl+Shift+V.

Ghostty demande la permission avant qu'un programme puisse *lire* le presse-papiers. Si aucun outil de presse-papiers
n'est installé, Navigator n'attend pas votre réponse et colle à la place sa propre dernière copie. Pour laisser
Navigator lire le presse-papiers sans demander, ajoutez :

```
clipboard-read = allow
```

Pour voir quelles touches Ghostty attribue, lancez `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Ces terminaux reposent tous sur la même bibliothèque (VTE), qui traite elle-même **Ctrl+Ins** (copier) et
**Shift+Ins** (coller la sélection primaire). Aucun réglage ne permet de rendre ces touches, utilisez donc
**Ctrl+C / Ctrl+X / Ctrl+V** (ou Ctrl+Alt+C / X / V) à la place.

Ils ignorent aussi les demandes d'un programme d'utiliser le presse-papiers, donc **un outil de presse-papiers est
indispensable** pour copier depuis Navigator.

Dans **xfce4-terminal**, ouvrez aussi *Edit > Preferences > Advanced* et activez **Disable all menu access keys** et
**Disable menu shortcut key**. Sinon, le terminal ouvre ses propres menus sur Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H et F10, que Navigator utilise. Cela n'a rien à voir avec le presse-papiers, mais c'est le prochain problème que
vous rencontreriez.

### PyCharm et les autres IDE JetBrains

Le terminal intégré ignore les demandes d'un programme d'utiliser le presse-papiers, installez donc un outil de
presse-papiers. Avec *Presse-papiers du système* désactivé, copier et coller à l'intérieur de Navigator fonctionne
sans outil.

## Sans outil de presse-papiers

Navigator fonctionne encore sans outil de presse-papiers installé :

- Copier et coller **à l'intérieur de Navigator** fonctionnent. Quand le presse-papiers du bureau ne peut pas être lu,
  Navigator colle sa propre dernière copie. La première fois que cela arrive, un message suggère d'installer un outil
  de presse-papiers.
- Copier **depuis Navigator** vers d'autres programmes ne fonctionne que si votre terminal accepte la demande (Ghostty
  l'accepte ; xfce4-terminal, GNOME Terminal et PyCharm non).
- Coller **dans Navigator** depuis d'autres programmes fonctionne toujours avec la touche de collage propre à votre
  terminal (Ctrl+Shift+V).

Le revers est que Coller dans Navigator peut alors coller ce que *vous avez copié en dernier dans Navigator*, et non
ce que vous avez copié depuis dans un autre programme.

## Sur un serveur distant via ssh

Quand vous lancez Navigator sur une autre machine via ssh, Navigator tourne *là-bas*, mais le presse-papiers que vous
voulez est sur *votre* ordinateur. Un outil de presse-papiers sur le serveur ne peut pas aider à lui seul : le serveur
n'a pas de bureau, donc `xclip` n'y a nulle part où mettre le texte. Il y a trois moyens de franchir l'écart, et vous
pouvez en utiliser plusieurs.

**Copier et coller à l'intérieur de Navigator fonctionne toujours**, quoi que vous régliez. Quand le presse-papiers de
votre ordinateur est hors d'atteinte, Navigator colle sa propre dernière copie.

### Coller vers le serveur : la touche de collage de votre terminal

Le collage propre à votre terminal (en général **Ctrl+Shift+V**, ou son menu) tape votre presse-papiers local dans la
session ssh. Il ne demande aucun réglage et c'est le moyen le plus rapide d'apporter du texte depuis votre ordinateur,
puisque rien n'a besoin de faire l'aller-retour pour le chercher. Les touches Coller de Navigator ne servent que pour
le texte copié dans Navigator.

### Copier vers votre ordinateur : votre terminal (OSC 52)

Navigator demande à votre terminal local de placer le texte copié dans votre presse-papiers, grâce à une fonction des
terminaux appelée OSC 52. La demande descend la connexion ssh comme n'importe quelle autre sortie, elle n'a donc
besoin de rien sur le serveur. Que cela fonctionne dépend de votre terminal **local** :

| Terminal                                  | Copie vers votre ordinateur                      |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Fonctionne                                       |
| kitty                                     | Fonctionne (`clipboard_control` doit autoriser `write-clipboard`, ce qu'il fait par défaut) |
| Alacritty                                 | Fonctionne (`osc52` dans `[terminal]` ne doit pas valoir `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Non pris en charge ; utilisez le transfert X11 (ci-dessous) |
| PyCharm et les autres terminaux JetBrains | Non pris en charge                               |

Pour tester votre terminal sans Navigator, lancez ceci sur le serveur puis collez sur votre ordinateur :

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Si `hello` arrive, copier depuis Navigator fonctionne aussi. Sinon, votre terminal ignore OSC 52.

OSC 52 peut aussi *lire* le presse-papiers, mais la plupart des terminaux refusent ou vous demandent d'abord ; pour
coller vers le serveur, utilisez donc la touche de collage du terminal.

### Dans les deux sens : le transfert X11

ssh peut acheminer les connexions X11 du serveur jusqu'à votre ordinateur. Le serveur obtient alors un `DISPLAY` qui
mène à votre bureau, et l'outil de presse-papiers de Navigator sur le serveur atteint **votre** presse-papiers, pour
copier comme pour coller, quoi que prenne en charge votre terminal.

Il vous faut :

- **Sur votre ordinateur** : un serveur X. Tout bureau X11 en a un ; sous Wayland, XWayland fait l'affaire et partage
  le presse-papiers avec les programmes Wayland.
- **Sur le serveur** : `xclip` (ou `xsel`) et `xauth` (`sudo apt install xclip xauth`, ou `sudo dnf install xclip
  xorg-x11-xauth`), et `X11Forwarding yes` dans `/etc/ssh/sshd_config`, ce que la plupart des distributions règlent
  déjà. Vérifiez avec `sudo sshd -T | grep -i x11forwarding`.

Connectez-vous ensuite avec **`-Y`** :

```sh
ssh -Y user@server
```

La première fois, vous verrez peut-être `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. C'est sans
conséquence : `xauth` crée le fichier et le message ne revient pas. Pour vérifier que cela fonctionne :

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Lancez Navigator depuis cette même session, avec *Presse-papiers du système* activé. Pour transférer X11 à chaque
connexion à ce serveur, ajoutez ceci à `~/.ssh/config` sur votre ordinateur :

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

À savoir :

- **Sécurité.** `-Y` confie votre session X au serveur : un programme qui y tourne, ou quiconque y est root, peut lire
  vos frappes, votre écran et votre presse-papiers pendant que vous êtes connecté. Ne l'utilisez qu'avec des serveurs
  de confiance. Le simple `-X` restreint le serveur, mais la restriction peut aussi empêcher `xclip` de lire votre
  presse-papiers, et le collage risque alors de ne pas fonctionner.
- **Coller prend un court instant.** Chaque collage de Navigator lance `xclip` sur le serveur, qui va chercher votre
  presse-papiers à travers le réseau. Quelques centaines de millisecondes sont normales via Internet. La touche de
  collage de votre terminal évite l'aller-retour. Si la récupération prend plus de 2 secondes, Navigator abandonne et
  colle sa propre dernière copie.
- **Une copie peut disparaître à la déconnexion.** `xclip` continue de servir le texte copié depuis le serveur ;
  collez-le donc quelque part sur votre ordinateur avant de vous déconnecter si vous en avez besoin ensuite.

### Dans tmux ou screen

Dans **tmux**, laissez tmux transmettre les demandes de copie OSC 52 à votre terminal en ajoutant ceci à
`~/.tmux.conf` :

```
set -g set-clipboard on
```

Le transfert X11 fonctionne dans tmux tant que la session tmux a été lancée depuis une session ssh avec transfert.
Une session créée plus tôt, ou rattachée depuis une nouvelle connexion, garde l'ancien `DISPLAY`. Lancez-y
`export DISPLAY=...` avec la nouvelle valeur, ou démarrez Navigator dans une nouvelle fenêtre tmux.

Si un terminal affiche des caractères parasites quand vous copiez, vous pouvez désactiver la voie du terminal en
lançant Navigator avec `NAVKIT_CLIPBOARD=off nav`.

## Dépannage

**Copier ne fait rien, ou le texte n'arrive pas dans les autres programmes.**
Aucun outil de presse-papiers n'est installé, et votre terminal ignore la demande de Navigator. Installez `xclip` ou
`wl-clipboard` (voir [Démarrage rapide](#démarrage-rapide)).

**Coller colle un ancien texte, pas ce que je viens de copier dans un autre programme.**
Navigator n'a pas pu lire le presse-papiers du bureau et a utilisé sa propre dernière copie. Installez un outil de
presse-papiers. Dans Ghostty, vous pouvez aussi régler `clipboard-read = allow`. En attendant, utilisez la touche de
collage de votre terminal (Ctrl+Shift+V).

**Shift+Ins colle autre chose que Ctrl+V.**
Votre terminal a intercepté Shift+Ins et collé la *sélection primaire* (le dernier texte que vous avez surligné, où
que ce soit) au lieu du presse-papiers. Dans Ghostty, libérez la touche comme indiqué plus haut. Dans xfce4-terminal
et GNOME Terminal, utilisez Ctrl+V.

**Une touche ne fait rien du tout.**
Votre terminal ou votre bureau garde probablement cette touche. Depuis une copie des sources de Navigator, vous pouvez
voir ce qui arrive réellement :

```sh
./venv/bin/python tools/keyprobe.py
```

Appuyez sur la touche. Si rien ne s'affiche, le terminal l'a gardée. Appuyez deux fois sur `q` pour quitter. Utilisez
une autre des touches citées plus haut, ou attribuez la vôtre (section suivante).

**Via ssh, le texte copié n'atteint jamais mon ordinateur.**
Le serveur n'a pas de bureau, et votre terminal local ignore OSC 52. Utilisez le transfert X11 (`ssh -Y`), ou un
terminal qui prend en charge OSC 52 ; voir [Sur un serveur distant via ssh](#sur-un-serveur-distant-via-ssh).

**Via ssh, coller prend un moment.**
Avec le transfert X11, chaque collage va chercher votre presse-papiers à travers le réseau. Utilisez la touche de
collage de votre terminal (Ctrl+Shift+V) pour le texte venant de votre ordinateur ; elle n'a pas besoin de
l'aller-retour.

**Cela fonctionne dans un terminal et pas dans un autre.**
C'est normal. Consultez ce terminal dans [Remarques sur les terminaux](#remarques-sur-les-terminaux).

## Changer les touches

Chaque touche peut être changée dans **Options > Configuration > Raccourcis clavier**, ou dans
`~/.config/navigator/keybindings.ini`. Une commande peut avoir plusieurs touches, séparées par des virgules :

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Une touche ne peut appartenir qu'à une seule commande au même endroit. Pour donner Ctrl+C à autre chose dans
l'éditeur, retirez-la d'abord de `clipboard_copy`.

Navigator écrit le fichier avec toutes ses valeurs par défaut au premier démarrage, et garde ce qui y est écrit. Si
votre fichier est plus ancien qu'un changement des valeurs par défaut, il garde vos anciennes touches. Choisissez la
commande dans la boîte Raccourcis clavier et appuyez sur **Par défaut** pour prendre les nouvelles.
