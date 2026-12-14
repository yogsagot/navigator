<!-- source: 2dc25dfcc489 -->
# PopupMenu

Ein eigenständig geöffnetes Menüfeld an beliebiger Stelle, das mit dem gewählten Eintrag antwortet: `TMenuPopup` von Turbo Vision, mit dem DOS Navigator die Laufwerksbuchstaben über einem Panel anbot. Es läuft wie ein Dialog: `execute()` gibt das gewählte `MenuItem` zurück, oder None bei Esc.

![Ein Popup mit dem Titel "Go to", sein Untermenü Recent daneben geöffnet](../../en/widgets/shots/popup-menu.svg)

Seine Einträge brauchen keinen Befehl: Das Popup antwortet mit dem Eintrag, und der Aufrufer handelt danach. Ein Eintrag, der doch einen Befehl nennt, ist ausgegraut, solange nichts ihn ausführen kann.

## In Markup

Die Einträge sind ein `SubMenu`, deklariert wie jedes Menü; das Popup wird aus Python erzeugt und ausgeführt:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## In Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

Führen Sie es in einer Task aus, die der Handler startet, nie mit await innerhalb des Handlers, und lesen Sie die Antwort:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## Eigenschaften

Alle gehören zum Konstruktor: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Standard | Bedeutung |
|---|---|---|
| `menu` | ein leeres `SubMenu` | Die Einträge. |
| `x`, `y` | `0`, `0` | Die linke obere Ecke des Feldes auf dem Bildschirm; zurück auf ihn verschoben, wenn es nicht passen würde. |
| `current` | `-1` | Der beim Öffnen ausgewählte Eintrag; -1 für den ersten, der es sein kann. |
| `title`, `footer` | `""` | Beschriftungen im oberen und unteren Rahmen des Feldes. |
| `behind` | `None` | Das Widget, aus dessen Sicht entschieden wird, ob der Befehl eines Eintrags aktiviert ist. |
| `keys` | `()` | Tasten, die das Feld auf dem ausgewählten Eintrag schließen; `pressed` sagt, welche, `selected`, wo. |
| `buttons` | `("left",)` | Die Maustasten, die wählen; ein Kontextmenü fügt `"right"` hinzu. |
| `submenu` | `None` | `(index, current)`: ein Untermenü des ersten Feldes, das sofort geöffnet wird, und sein auszuwählender Eintrag. |
| `hints` | `()` | Was die Tastenleiste anzeigt, solange es offen ist, als Paare `(label, caption)`. |
| `help_topic` | `""` | Was F1 zeigt, wenn der ausgewählte Eintrag kein Thema nennt. |

Nachdem es sich geschlossen hat, ist `selected` der Index des ausgewählten Eintrags und `pressed` die Taste aus `keys`, die es geschlossen hat, oder None. Ein Feld, das höher ist als der Bildschirm, wird auf ihn gekürzt und scrollt.

## Tasten

| Taste | Wirkung |
|---|---|
| Up, Down, Home, End | Bewegen, Trennlinien überspringen und am Ende umbrechen |
| PgUp, PgDn | Um die Höhe des Feldes, wenn es scrollt |
| Enter, der markierte Buchstabe | Wählen; ein Untermenü öffnet sich neben seinem Eintrag |
| Right, Left | Das ausgewählte Untermenü öffnen; das oberste Feld schließen |
| Esc | Das oberste Feld schließen; das letzte antwortet None |
| F1 | Hilfe: das `help_topic` des ausgewählten Eintrags |

Ein Klick wählt, worauf die Maustaste losgelassen wird; ein Drücken außerhalb aller Felder schließt das Popup.

## Siehe auch

- [`PopupMenu` in der Bibliotheksreferenz](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Fenster und Menüs](../10-windows-and-menus.md)
