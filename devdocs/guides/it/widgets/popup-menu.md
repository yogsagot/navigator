<!-- source: 2dc25dfcc489 -->
# PopupMenu

Un riquadro di menu aperto da solo, in qualsiasi punto, che risponde con la voce scelta: il `TMenuPopup` di Turbo
Vision, ciò che DOS Navigator eseguiva per offrire le lettere delle unità sopra un pannello. Si esegue come una
finestra di dialogo: `execute()` restituisce il `MenuItem` scelto, oppure None per Esc.

![Un popup intitolato "Go to" con il sottomenu Recent aperto accanto](../../en/widgets/shots/popup-menu.svg)

Le sue voci non hanno bisogno di un comando: il popup risponde con la voce e chi lo ha chiamato agisce di
conseguenza. Una voce che indica un comando è in grigio finché nulla può eseguirlo.

## Nel markup

Le voci sono un `SubMenu`, dichiarato come qualsiasi menu; il popup si crea e si esegue da Python:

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

Eseguilo da un task avviato dal gestore, senza mai attenderlo con await dentro il gestore, e leggi la risposta:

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

## Proprietà

Sono tutte argomenti del costruttore: `PopupMenu(menu, x, y, *, ...)`.

| Argomento | Predefinito | Che cos'è |
|---|---|---|
| `menu` | un `SubMenu` vuoto | Le voci. |
| `x`, `y` | `0`, `0` | L'angolo superiore sinistro del riquadro sullo schermo; viene riportato dentro lo schermo se non ci starebbe. |
| `current` | `-1` | La voce selezionata all'apertura; -1 per la prima selezionabile. |
| `title`, `footer` | `""` | Didascalie nella cornice superiore e inferiore del riquadro. |
| `behind` | `None` | Il widget dal cui punto di vista si decide se il comando di una voce è abilitato. |
| `keys` | `()` | Tasti che chiudono il riquadro sulla voce selezionata; `pressed` dice quale, `selected` dove. |
| `buttons` | `("left",)` | I pulsanti del mouse che scelgono; un menu contestuale aggiunge `"right"`. |
| `submenu` | `None` | `(index, current)`: un sottomenu del primo riquadro da aprire subito, e la sua voce da selezionare. |
| `hints` | `()` | Cosa dice la barra dei tasti mentre è aperto, come coppie `(label, caption)`. |
| `help_topic` | `""` | Cosa mostra F1 quando la voce selezionata non indica alcun argomento. |

Dopo la chiusura, `selected` è l'indice della voce che era selezionata e `pressed` il tasto di `keys` che lo ha
chiuso, oppure None. Un riquadro più alto dello schermo viene tagliato alla sua altezza e scorre.

## Tasti

| Tasto | Cosa fa |
|---|---|
| Up, Down, Home, End | Spostamento, saltando i separatori e ricominciando dall'altro capo |
| PgUp, PgDn | L'altezza di un riquadro, quando scorre |
| Enter, la lettera evidenziata | Sceglie; un sottomenu si apre accanto alla sua voce |
| Right, Left | Apre il sottomenu selezionato; chiude il riquadro in cima |
| Esc | Chiude il riquadro in cima; l'ultimo risponde None |
| F1 | Guida: l'`help_topic` della voce selezionata |

Un clic sceglie la voce su cui viene rilasciato; una pressione fuori da ogni riquadro chiude il popup.

## Vedi anche

- [`PopupMenu` nel riferimento della libreria](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Finestre e menu](../10-windows-and-menus.md)
