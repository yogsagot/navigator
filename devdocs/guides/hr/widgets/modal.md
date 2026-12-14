<!-- source: a743ccc0260b -->
# Modal

Nepomičan, centriran, uokviren okvir koji drži sav unos dok se ne zatvori: okvir, naslov i ikona za zatvaranje koje
ima svaki [Dialog](dialog.md), bez gumba i odgovora. Koristite ga za okvir koji nešto prikazuje i koji kod uklanja,
poput „pričekajte“; za sve što nešto pita koristite `Dialog`.

![Modalni okvir koji javlja da čita direktorij](../../en/widgets/shots/modal.svg)

## U označavanju

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Veličina je vezana za `modal_width` i `modal_height`, a okvir je centriran: postavite njih, nikad `width` i
`height`, inače se okvir pri prikazu rastegne na cijeli zaslon.

## U Pythonu

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modalni okvir nema `execute()`: postavite ga aplikacijinim `overlay()` i uklonite s `close()`. Tipke i klikovi izvan
njega ne dosežu ništa dok je prikazan, a fokus se vraća ondje gdje je bio kad se zatvori.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `title` | `""` | Centriran na gornjem rubu, s razmakom sa svake strane. |
| `modal_width`, `modal_height` | `50`, `10` | Veličina koju traži; centriran je. |
| `closable` | `True` | Iscrtava li se kut `[■]` i zatvara li klik na njega okvir. |
| `first_focus` | `None` | Kontrola u koju tipkovnica ide prva, ili prva po redoslijedu tipke Tab. |
| `help_topic` | `""` | Ono što F1 prikazuje dok je tipkovnica ovdje. |

Svojstva stila: `border` (zadano `double`) i dijelovi `::title` i `::icon`. Modalni okvir baca sjenu.

## Tipke

| Tipka | Što radi |
|---|---|
| Alt+slovo | Aktivira kontrolu čiji natpis označava to slovo znakom `~` |

Tab i Esc pripadaju klasi [Dialog](dialog.md); goli modalni okvir prepušta ih svojim kontrolama.

## Vidi također

- [`Modal` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
