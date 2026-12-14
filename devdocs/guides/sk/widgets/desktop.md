<!-- source: 1c0cf3dcafd1 -->
# Desktop

Vrstva, na ktorej žijú okná: `TDeskTop` z Turbo Vision, bez jeho pozadia. Udržiava poradie okien (vrchné má
klávesnicu), čísluje ich od 1 do 9 a vykonáva príkazy okien: zväčšiť, ďalšie, zavrieť, vedľa seba, kaskáda, zoznam.
Pracovná plocha sama nič nevykresľuje, takže medzi oknami presvitá to, čo je za ňou; tu je to vzor pracovnej plochy
DOS Navigatora.

![Dve prekrývajúce sa okná na pracovnej ploche, druhé navrchu a aktívne](../../en/widgets/shots/desktop.svg)

## V značkovaní

Okná deklarované ako potomkovia pracovnej plochy sú na nej od začiatku, očíslované v poradí; posledné je navrchu.
Ich obdĺžniky sú stav, ktorý mení používateľ, preto sa zadávajú cez `=`, nikdy sa neviažu.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Pracovnú plochu umiestnite tam, kam môžu ísť okná, zvyčajne tak, aby vypĺňala pás medzi lištou ponúk a lištou
klávesov; jej veľkosť viaže ten, kto ju umiestňuje, a keď sa zmenší, každé okno sa na ňu vráti späť.

## V Pythone

`open()` pridá okno navrch, očísluje ho a dá mu klávesnicu:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Potom, keď aplikácia beží:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Vlastnosti a metódy

| Názov | Čo to je |
|---|---|
| `active_window` | Vrchné okno, ktoré má klávesnicu; `None` na prázdnej pracovnej ploche. Reaktívna. |
| `open_windows` | Okná v poradí, v akom prišli, n-tica nahradená pri otvorení alebo zatvorení okna. Reaktívna: naviažte sa na ňu, ak ich chcete vypísať. |
| `open(window)` | Položí okno navrch, očísluje ho a dá mu klávesnicu. |
| `activate(window)` | Vynesie okno navrch a vráti mu ovládací prvok, ktorý mal naposledy jeho klávesnicu. |
| `close_window(window)` | Odoberie okno; aktivuje sa ďalšie a čísla sa posunú. |
| `windows()` | Okná zdola nahor. |
| `window_numbered(n)` | Okno s číslom *n*, ak existuje. |
| `next_window()`, `previous_window()` | Aktivuje ďalšie alebo predchádzajúce okno. |
| `tile()`, `cascade()`, `close_all()` | *Okno > Vedľa seba*, *Kaskáda* a *Zavrieť všetko* DOS Navigatora. |

## Udalosti a klávesy

| Udalosť | Kedy |
|---|---|
| `OpenedEvent` | Počas behu aplikácie sa otvorilo okno. |
| `EmptiedEvent` | Zatvorilo sa posledné okno. |

| Kláves | Čo robí |
|---|---|
| Ctrl+F5 | Zmení veľkosť aktívneho okna alebo ho presunie |
| Alt+Z | Zväčší aktívne okno |
| F9, Shift+F9 | Ďalšie alebo predchádzajúce okno |
| Ctrl+F4 | Zavrie aktívne okno |
| Alt+0, Win+0 | Zoznam okien |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Okno s daným číslom |

Klávesy sa k pracovnej ploche dostanú až po vlastných potomkoch aktívneho okna, takže okno si môže niektorý
ponechať pre seba.

## Pozri tiež

- [`Desktop` v referenčnej príručke knižnice](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Okná a ponuky](../10-windows-and-menus.md)
