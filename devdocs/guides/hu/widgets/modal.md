<!-- source: a743ccc0260b -->
# Modal

Rögzített, középre igazított, keretes doboz, amely minden bevitelt magánál tart, amíg be nem zárul: a keret, a cím és
a bezáró ikon, amely minden [Dialog](dialog.md)-nak megvan, a gombok és a válasz nélkül. Olyan dobozhoz használja,
amely valamit megmutat, és amelyet kód vesz le, például egy „kérem, várjon” üzenethez; minden kérdezéshez `Dialog`-ot
használjon.

![Egy modális doboz, amely szerint egy könyvtárat olvas](../../en/widgets/shots/modal.svg)

## A jelölőnyelvben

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

A méret a `modal_width`-hez és a `modal_height`-hoz van kötve, a doboz pedig középre kerül: ezeket állítsa, soha ne a
`width`-et és a `height`-et, különben a doboz megjelenítéskor az egész képernyőre nyúlik.

## Pythonban

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Egy modális doboznak nincs `execute()`-ja: az alkalmazás `overlay()`-ével tegye ki, és a `close()`-zal vegye le.
Amíg kint van, a rajta kívüli billentyűk és kattintások semmit sem érnek el, bezárásakor pedig a fókusz visszakerül
oda, ahol volt.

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

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `title` | `""` | A felső szélen középen, mindkét oldalán egy szóközzel. |
| `modal_width`, `modal_height` | `50`, `10` | A kért méret; középre kerül. |
| `closable` | `True` | Kirajzolódik-e a `[■]` sarok, és bezárja-e a dobozt egy rá való kattintás. |
| `first_focus` | `None` | A vezérlőelem, amelyre a billentyűzet először kerül, vagy a tabulálási sorrend első eleme. |
| `help_topic` | `""` | Amit az F1 mutat, amíg itt van a billentyűzet. |

Stílustulajdonságok: `border` (alapértéke `double`), valamint a `::title` és az `::icon` rész. Egy modális doboz
árnyékot vet.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Alt+betű | Aktiválja azt a vezérlőelemet, amelynek felirata `~`-vel jelöli azt a betűt |

A Tab és az Esc egy [Dialog](dialog.md)-é; egy puszta modális doboz a vezérlőelemeire hagyja őket.

## Lásd még

- [`Modal` a könyvtári referenciában](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
