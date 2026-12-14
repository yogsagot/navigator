<!-- source: a743ccc0260b -->
# Modal

O casetă fixă, centrată și încadrată, care reține toată intrarea până se închide: cadrul, titlul și pictograma de închidere pe care le are orice [Dialog](dialog.md), fără butoane și fără răspuns. Folosiți-o pentru o casetă care arată ceva și este închisă din cod, cum ar fi un „vă rugăm așteptați”; folosiți un `Dialog` pentru orice întreabă ceva.

![O casetă modală care spune că citește un director](../../en/widgets/shots/modal.svg)

## În marcaj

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

Dimensiunea este legată de `modal_width` și `modal_height`, iar caseta este centrată: setați-le pe acestea, niciodată `width` și `height`, altfel caseta este întinsă pe tot ecranul când este afișată.

## În Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

O casetă modală nu are `execute()`: afișați-o cu `overlay()` al aplicației și închideți-o cu `close()`. Tastele și clicurile din afara ei nu ajung nicăieri cât timp este afișată, iar focusul revine unde era când se închide.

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

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `title` | `""` | Centrat pe marginea de sus, cu câte un spațiu de fiecare parte. |
| `modal_width`, `modal_height` | `50`, `10` | Dimensiunea pe care o cere; este centrată. |
| `closable` | `True` | Dacă colțul `[■]` este desenat și un clic pe el închide caseta. |
| `first_focus` | `None` | Controlul la care ajunge mai întâi tastatura, sau primul în ordinea Tab. |
| `help_topic` | `""` | Ce arată F1 cât timp tastatura este aici. |

Proprietăți de stil: `border` (implicit `double`) și părțile `::title` și `::icon`. O casetă modală aruncă o umbră.

## Taste

| Tastă | Ce face |
|---|---|
| Alt+literă | Activează controlul al cărui titlu marchează acea literă cu `~` |

Tab și Esc sunt ale unui [Dialog](dialog.md); o casetă modală simplă le lasă controalelor sale.

## Vedeți și

- [`Modal` în referința bibliotecii](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
