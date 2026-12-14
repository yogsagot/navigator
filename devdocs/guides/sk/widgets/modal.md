<!-- source: a743ccc0260b -->
# Modal

Pevný, vycentrovaný rámček s rámom, ktorý drží všetok vstup, kým sa nezavrie: rám, titulok a ikona zavretia, ktoré má
každý [Dialog](dialog.md), bez tlačidiel a odpovede. Použite ho pre okno, ktoré niečo ukazuje a ktoré zatvorí kód,
napríklad „čakajte, prosím“; pre všetko, čo sa pýta, použite `Dialog`.

![Modálne okno, ktoré hlási, že číta adresár](../../en/widgets/shots/modal.svg)

## V značkovaní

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

Veľkosť je naviazaná na `modal_width` a `modal_height` a okno je vycentrované: nastavte tie, nikdy `width`
a `height`, inak sa okno pri zobrazení roztiahne na celú obrazovku.

## V Pythone

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modálne okno nemá `execute()`: zobrazte ho cez `overlay()` aplikácie a zatvorte ho cez `close()`. Kým je zobrazené,
klávesy a kliknutia mimo neho nič nedosiahnu a po jeho zavretí sa fokus vráti tam, kde bol.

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

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `title` | `""` | Vycentrovaný na hornom okraji, s medzerou z oboch strán. |
| `modal_width`, `modal_height` | `50`, `10` | Veľkosť, o ktorú žiada; je vycentrované. |
| `closable` | `True` | Či sa kreslí roh `[■]` a kliknutie naň okno zavrie. |
| `first_focus` | `None` | Ovládací prvok, na ktorý ide klávesnica najprv, alebo prvý v poradí tabulátora. |
| `help_topic` | `""` | Čo ukáže F1, kým je klávesnica tu. |

Vlastnosti štýlu: `border` (predvolene `double`) a časti `::title` a `::icon`. Modálne okno vrhá tieň.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Alt+písmeno | Aktivuje ovládací prvok, ktorého popis označuje toto písmeno pomocou `~` |

Tab a Esc patria [Dialog](dialog.md); samotné modálne okno ich nechá svojim ovládacím prvkom.

## Pozri tiež

- [`Modal` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
