<!-- source: a743ccc0260b -->
# Modal

Fastur, miðjaður, innrammaður kassi sem heldur öllu inntaki þar til hann lokast: ramminn, titillinn og
lokunartáknið sem hver [Dialog](dialog.md) hefur, án hnappanna og svarsins. Notaðu hann fyrir kassa sem sýnir
eitthvað og er tekinn niður af kóða, eins og „bíddu aðeins“; notaðu `Dialog` fyrir allt sem spyr.

![Einráður (modal) kassi sem segir að verið sé að lesa möppu](../../en/widgets/shots/modal.svg)

## Í ívafi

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

Stærðin er bundin við `modal_width` og `modal_height`, og kassinn er miðjaður: stilltu þau, aldrei `width` og
`height`, annars er kassinn teygður yfir allan skjáinn þegar hann er sýndur.

## Í Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Einráður kassi hefur enga `execute()`: settu hann upp með `overlay()` forritsins og taktu hann niður með `close()`.
Lyklar og smellir utan hans ná engu meðan hann er uppi, og fókusinn fer aftur þangað sem hann var þegar kassinn
lokast.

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

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `title` | `""` | Miðjaður á efri brúninni, með bil hvorum megin. |
| `modal_width`, `modal_height` | `50`, `10` | Stærðin sem hann biður um; hann er miðjaður. |
| `closable` | `True` | Hvort hornið `[■]` er teiknað og smellur á það lokar kassanum. |
| `first_focus` | `None` | Stýringin sem lyklaborðið fer fyrst í, eða sú fyrsta í tab-röðinni. |
| `help_topic` | `""` | Það sem F1 sýnir meðan lyklaborðið er hérna inni. |

Stíleiginleikar: `border` (sjálfgefið `double`) og hlutarnir `::title` og `::icon`. Einráður kassi varpar skugga.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Alt+stafur | Virkjar stýringuna sem merkir þann staf í yfirskrift sinni með `~` |

Tab og Esc tilheyra [Dialog](dialog.md); `Modal` einn og sér lætur stýringum sínum þá eftir.

## Sjá einnig

- [`Modal` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
