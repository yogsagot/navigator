<!-- source: 1c0cf3dcafd1 -->
# Desktop

Vrstva, na které žijí okna: `TDeskTop` z Turbo Vision, bez jeho pozadí. Udržuje pořadí oken (horní má klávesnici),
čísluje je od 1 do 9 a provádí příkazy oken: zvětšit, další, zavřít, uspořádat jako dlaždice, uspořádat do kaskády,
seznam. Plocha sama nic nevykresluje, takže mezi okny je vidět cokoli, co je za ní; zde je to vzor plochy DOS
Navigatoru.

![Dvě překrývající se okna na ploše, druhé nahoře a aktivní](../../en/widgets/shots/desktop.svg)

## Ve značkování

Okna deklarovaná jako potomci plochy jsou na ní od začátku, očíslovaná v pořadí; poslední je nahoře. Jejich obdélníky
jsou stav, který mění uživatel, proto se zadávají pomocí `=`, nikdy se nenavazují.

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

Umístěte plochu tam, kam smějí okna, obvykle tak, aby vyplnila pás mezi lištou nabídek a řádkem kláves; její
velikost naváže ten, kdo ji umísťuje, a každé okno se při jejím zmenšení vrátí zpět na ni.

## V Pythonu

`open()` přidá okno nahoru, očísluje ho a předá mu klávesnici:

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

Poté, za běhu aplikace:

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

## Vlastnosti a metody

| Jméno | Co to je |
|---|---|
| `active_window` | Horní okno, které má klávesnici; na prázdné ploše `None`. Reaktivní. |
| `open_windows` | Okna v pořadí, v jakém přišla, n-tice nahrazená, když se některé otevře nebo zavře. Reaktivní: navažte se na ni, chcete-li je vypsat. |
| `open(window)` | Položí okno nahoru, očísluje ho a předá mu klávesnici. |
| `activate(window)` | Vyzdvihne okno a vrátí klávesnici ovládacímu prvku, který ji v něm měl naposledy. |
| `close_window(window)` | Sejme okno; aktivuje se další a čísla se posunou. |
| `windows()` | Okna odspodu nahoru. |
| `window_numbered(n)` | Okno s číslem *n*, pokud existuje. |
| `next_window()`, `previous_window()` | Aktivuje další nebo předchozí okno. |
| `tile()`, `cascade()`, `close_all()` | *Okno > Dlaždice*, *Kaskáda* a *Zavřít vše* z DOS Navigatoru. |

## Události a klávesy

| Událost | Kdy |
|---|---|
| `OpenedEvent` | Za běhu aplikace bylo otevřeno okno. |
| `EmptiedEvent` | Bylo zavřeno poslední okno. |

| Klávesa | Co dělá |
|---|---|
| Ctrl+F5 | Změní velikost nebo polohu aktivního okna |
| Alt+Z | Zvětší aktivní okno |
| F9, Shift+F9 | Další nebo předchozí okno |
| Ctrl+F4 | Zavře aktivní okno |
| Alt+0, Win+0 | Seznam oken |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Okno s tím číslem |

Klávesy dojdou k ploše až po potomcích aktivního okna, takže si okno může některou vzít pro sebe.

## Viz také

- [`Desktop` v referenční příručce knihovny](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Okna a nabídky](../10-windows-and-menus.md)
