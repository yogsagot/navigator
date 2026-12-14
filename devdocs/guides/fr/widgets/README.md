<!-- source: 89d12b181222 -->
# Vitrine des widgets

Chaque widget que partagent navkit et navml, une page chacun : son apparence, comment le déclarer en `.nml`, comment
le construire en Python, et ses propriétés, événements et touches. Les images sont dessinées à partir de l'exemple
Python de chaque page, dans le thème par défaut de Navigator, par `tools/widget_shots.py`.

Lisez d'abord [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md) et
[Les widgets depuis Python](../11-widgets-from-python.md) pour voir comment ils s'assemblent.

## Texte et boutons

- [StaticText](static-text.md) -- du texte qui ne reçoit jamais le focus, renvoyé à la ligne ou non
- [Label](label.md) -- une légende dont la lettre marquée donne le focus à un autre contrôle
- [Button](button.md) -- un bouton poussoir : une commande, ou un clic à traiter
- [ButtonRow](button-row.md) -- les propres boutons d'une boîte de dialogue, centrés sur une rangée

## Saisie

- [InputLine](input-line.md) -- une ligne de texte modifiable
- [Field](field.md) -- une légende, une ligne de saisie et un bouton d'historique sur une rangée
- [MaskedLine](masked-line.md) -- une ligne qui n'accepte que ce que son masque permet
- [MaskedField](masked-field.md) -- une ligne masquée avec sa légende
- [HexLine](hex-line.md) -- des octets saisis en hexadécimal

## Choix

- [CheckBoxes](check-boxes.md) -- plusieurs interrupteurs marche/arrêt, une seule valeur de bits
- [RadioButtons](radio-buttons.md) -- un choix parmi plusieurs
- [ChoiceLine](choice-line.md) -- un choix parmi plusieurs, affiché sur une ligne
- [ChoiceField](choice-field.md) -- une ligne de choix avec sa légende
- [DropDown](drop-down.md) -- une liste qui se déroule sous une ligne
- [ColorSelector](color-selector.md) -- une couleur de premier plan et une de fond choisies parmi les seize

## Listes et arbres

- [ListViewer](list-viewer.md) -- une liste défilante avec un curseur
- [TreeView](tree-view.md) -- un arbre qui ouvre et ferme ses branches
- [HistoryList](history-list.md) -- les lignes saisies auparavant, et l'`History` derrière elles
- [FileList](file-list.md) -- les fichiers d'un répertoire, pour une boîte de dialogue de fichiers
- [FileDialog](file-dialog.md) -- ouvrir ou enregistrer un fichier

## Dates et heures

- [DateField](date-field.md) -- une date saisie par parties, avec un bouton de calendrier
- [DateButton](date-button.md) -- un bouton qui déroule un calendrier, et le `Calendar` qu'il contient
- [TimeField](time-field.md) -- une heure saisie par parties, avec un bouton de sélecteur
- [TimeButton](time-button.md) -- un bouton qui déroule un sélecteur d'heure

## Boîtes de dialogue et regroupement

- [Modal](modal.md) -- une boîte encadrée qui garde le clavier jusqu'à sa fermeture
- [Dialog](dialog.md) -- un modal avec une rangée de boutons et une réponse
- [GroupBox](group-box.md) -- un cadre avec une légende autour de contrôles liés
- [ScrollBar](scroll-bar.md) -- une barre avec des flèches et un curseur de défilement
- [TabView](tab-view.md) -- des pages derrière des onglets, et le `TabPage` qui en est une
- [TabStrip](tab-strip.md) -- une rangée d'onglets à elle seule

## Dispositions

- [HorizontalLayout](horizontal-layout.md) -- les enfants côte à côte
- [VerticalLayout](vertical-layout.md) -- les enfants les uns sous les autres
- [GridLayout](grid-layout.md) -- les enfants en lignes et en colonnes
- [DockLayout](dock-layout.md) -- les enfants ancrés aux bords, l'un remplissant le reste
- [StackLayout](stack-layout.md) -- les enfants empilés, un seul affiché
- [Spacer](spacer.md) -- un espace vide qu'une disposition étire

## Fenêtres

- [Desktop](desktop.md) -- la couche où vivent les fenêtres
- [Window](window.md) -- une fenêtre encadrée qui se déplace, se redimensionne et s'agrandit
- [WindowList](window-list.md) -- les fenêtres ouvertes sous forme de liste
- [WindowStrip](window-strip.md) -- les fenêtres ouvertes sous forme de rangée d'onglets
- [WindowManagerDialog](window-manager-dialog.md) -- la boîte de dialogue qui liste, change et ferme les fenêtres

## Menus

- [MenuBar](menu-bar.md) -- la rangée de menus, avec `SubMenu`, `MenuItem` et `MenuLine`
- [MenuBox](menu-box.md) -- la boîte que déroule un menu
- [PopupMenu](popup-menu.md) -- un menu affiché n'importe où qui répond l'entrée choisie
- [ContextMenu](context-menu.md) -- le menu du clic droit

## Retour d'information et temps

- [ProgressBar](progress-bar.md) -- la part d'un travail déjà faite
- [Spinner](spinner.md) -- un travail en cours, de durée inconnue
- [Toast](toast.md) -- un court message qui disparaît tout seul
- [Timer](timer.md) -- un tic de temps en temps, déclaré dans le balisage
- [OptionStrip](option-strip.md) -- des interrupteurs le long du bord d'un cadre

## Construire les vôtres

- [Control](control.md) -- la base de tout contrôle qu'atteint le clavier d'une boîte de dialogue
- [Cluster](cluster.md) -- la base des cases à cocher et des boutons radio
- [Widget](widget.md) -- la base navkit de tout ce qui est à l'écran
- [Tooltip](tooltip.md) -- l'indication affichée au-dessus d'un widget
