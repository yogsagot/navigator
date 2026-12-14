<!-- source: c05477d6bb32 -->
# Button

O casetă care se poate apăsa, cu un titlu centrat și o umbră din semiblocuri: `TButton` din Turbo Vision, așa cum îl desenează DOS Navigator. `►` și `◄` marchează butonul pe care l-ar apăsa Enter. Apăsat, cere comanda sa (`command`) sau emite un clic.

![O casetă de dialog cu un buton Browse lângă un câmp, deasupra butoanelor OK și Cancel](../../en/widgets/shots/button.svg)

## În marcaj

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Un buton are două rânduri înălțime (fața și umbra) și este cu o coloană mai lat decât fața sa. `on_click:` este un handler de un rând; fără acest rând, un clic pe un copil care are `id` ajunge în jumătatea Python ca `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## În Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Un buton care rulează o comandă în loc să emită un clic o primește ca `command=`: o clasă sau o instanță de comandă, cerută așa cum ar cere-o o tastă sau un element de meniu.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `text` | `""` | Titlul, cu o secvență `~A~` care marchează litera ce îl apasă. |
| `default` | `False` | Dacă Enter apasă acest buton de oriunde din caseta de dialog. Unul singur pe casetă de dialog. |
| `command` | `None` | O clasă sau o instanță de comandă cerută la apăsare; `None` emite în schimb un clic. |
| `flat` | `False` | Desenat fără umbră, fața umplând dreptunghiul: un buton mic, de un rând, lângă o linie. |
| `down` | `False` | Dacă este desenat apăsat: ținut sub mouse sau sub Space. |

## Evenimente și taste

| Eveniment | Când |
|---|---|
| `ClickEvent` (`on_click`) | Apăsat cu Enter, Space, Alt+litera sa sau cu un clic, și nu are `command` |

| Tastă | Ce face |
|---|---|
| Enter, Space | Îl apasă; Space face clic când este eliberată |
| Alt+literă | Mută tastatura pe el și îl apasă, de oriunde din caseta de dialog |
| Left, Up, Right, Down | Mută tastatura pe butonul vecin din rând |

Clicul vine când butonul mouse-ului este eliberat deasupra lui. Indiciul (tooltip) său numește tastele care îl apasă.

## Vedeți și

- [`Button` în referința bibliotecii](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md), [Evenimente, comenzi și taste](../05-events-commands-keys.md)
