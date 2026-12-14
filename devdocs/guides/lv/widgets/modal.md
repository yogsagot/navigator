<!-- source: a743ccc0260b -->
# Modal

Fiksēts, centrēts lodziņš ar rāmi, kas tur visu ievadi, līdz tas aizveras: rāmis, virsraksts un aizvēršanas ikona,
kas ir katram [Dialog](dialog.md), bez pogām un atbildes. Izmantojiet to lodziņam, kas kaut ko rāda un ko noņem kods,
piemēram, „lūdzu, uzgaidiet”; visam, kas kaut ko jautā, izmantojiet `Dialog`.

![Modāls lodziņš, kas saka, ka lasa direktoriju](../../en/widgets/shots/modal.svg)

## Iezīmēšanā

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

Izmērs ir piesaistīts `modal_width` un `modal_height`, un lodziņš ir centrēts: iestatiet tos, nekad ne `width` un
`height`, citādi, kad lodziņš tiek parādīts, tas tiek izstiepts pa visu ekrānu.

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

Modālam lodziņam nav `execute()`: parādiet to ar lietotnes `overlay()` un noņemiet ar `close()`. Kamēr tas ir
redzams, taustiņi un klikšķi ārpus tā neko nesasniedz, un, kad tas aizveras, fokuss atgriežas tur, kur bija.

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `title` | `""` | Centrēts uz augšējās malas, ar atstarpi katrā pusē. |
| `modal_width`, `modal_height` | `50`, `10` | Izmērs, ko tas prasa; tas ir centrēts. |
| `closable` | `True` | Vai tiek zīmēts stūris `[■]` un klikšķis uz tā aizver lodziņu. |
| `first_focus` | `None` | Vadīkla, uz kuru tastatūra pāriet vispirms, vai pirmā tabulēšanas secībā. |
| `help_topic` | `""` | Ko rāda F1, kamēr tastatūra ir šeit. |

Stila īpašības: `border` (pēc noklusējuma `double`) un daļas `::title` un `::icon`. Modāls lodziņš met ēnu.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Alt+burts | Aktivizē vadīklu, kuras parakstā šis burts iezīmēts ar `~` |

Tab un Esc pieder [Dialog](dialog.md); tukšs modāls lodziņš tos atstāj savām vadīklām.

## Skatīt arī

- [`Modal` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
