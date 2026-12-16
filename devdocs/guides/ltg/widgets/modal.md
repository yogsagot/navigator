<!-- source: a743ccc0260b -->
# Modal

Nūteikts, centrā nūlykts lūdzeņš ar ruomi, kurs patur vysu īvodu, da aizasataisa: ruomis, nūsaukums i aiztaiseišonys ikona, kaidi ir kotram [Dialog](dialog.md), tok bez pogom i atbiļdis. Lītojit jū lūdzeņam, kurs kaut kū ruoda i kuru nūjem kods, pīvadumam „lyudzu pagaidit”; kotram lūdzeņam, kurs kaut kū vaicoj, lītojit `Dialog`.

![Modals lūdzeņš, kurs soka, ka nūlosa direktoreju](../../en/widgets/shots/modal.svg)

## Īzeimēšonā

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

Lelums ir pīsaisteits `modal_width` i `modal_height`, i lūdzeņš teik nūlykts centrā: īstotit itūs, nikod `width` i `height`, cytaiž, kod lūdzeni paruoda, jis teik izstīpts par vysu ekranu.

## Python kodā

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modalam nav `execute()`: paruodit jū ar lītuotnis `overlay()` i nūjemit ar `close()`. Kamer jis ir ekranā, tausteni i klikšķi uorpus juo nikū nasasnīdz, i, kod jis aizasataisa, fokuss atsagrīž tur, kur jis beja.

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `title` | `""` | Centrā iz viersejuos molys, ar tukšumu nu obejom pusem. |
| `modal_width`, `modal_height` | `50`, `10` | Lelums, kuru jis prosa; jis teik nūlykts centrā. |
| `closable` | `True` | Voi styurs `[■]` teik zeimāts i klikšķs iz juo aiztaisa lūdzeni. |
| `first_focus` | `None` | Vadeikla, iz kuru tastatura īt pyrmuok, voi pyrmuo tabulacejis seceibā. |
| `help_topic` | `""` | Kū F1 ruoda, kamer tastatura ir itymā lūdzenī. |

Stila eipašeibys: `border` (piec nūklusiejuma `double`) i daļys `::title` i `::icon`. Modals mat ēnu.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Alt+burts | Aktivizej vadeiklu, kuruos parakstā itys burts ir atzeimāts ar `~` |

Tab i Esc pīdar [Dialog](dialog.md); tukšs modals jūs atstuoj sovom vadeiklom.

## Verīs ari

- [`Modal` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
