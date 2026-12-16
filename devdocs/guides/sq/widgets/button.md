<!-- source: c05477d6bb32 -->
# Button

Një kuti që shtypet, me titull në qendër dhe hije me gjysmë-blloqe: `TButton` i Turbo Vision, ashtu siç e vizaton DOS Navigator. `►` dhe `◄` shënojnë butonin që do të shtypte Enter. Kur shtypet, kërkon `command`-in e vet ose lëshon një klikim.

![Një kuti dialogu me butonin Browse pranë një fushe, mbi OK dhe Cancel](../../en/widgets/shots/button.svg)

## Në shënjim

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

Një buton është dy rreshta i lartë (faqja dhe hija e tij) dhe një kolonë më i gjerë se faqja. `on_click:` është një trajtues njërreshtor; pa këtë rresht, një klikim mbi një fëmijë me `id` arrin te gjysma Python si `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Në Python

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

Një buton që ekzekuton një komandë në vend që të lëshojë një klikim e merr atë si `command=`: një klasë ose instancë komande, e kërkuar ashtu siç do ta kërkonte një tast ose një zë menyje.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `text` | `""` | Titulli, me një varg `~A~` që shënon shkronjën që e shtyp. |
| `default` | `False` | Nëse Enter e shtyp këtë buton nga kudo në kutinë e dialogut. Një për çdo kuti dialogu. |
| `command` | `None` | Një klasë ose instancë komande për t'u kërkuar kur shtypet; `None` lëshon një klikim në vend të saj. |
| `flat` | `False` | Vizatohet pa hije, me faqen që mbush drejtkëndëshin: një buton i vogël njërreshtor pranë një rreshti. |
| `down` | `False` | Nëse vizatohet i shtypur: i mbajtur nën miun ose nën Space. |

## Ngjarjet dhe tastet

| Ngjarja | Kur |
|---|---|
| `ClickEvent` (`on_click`) | Shtypet me Enter, Space, Alt+shkronjën e vet ose me një klikim, dhe nuk ka `command` |

| Tasti | Çfarë bën |
|---|---|
| Enter, Space | E shtyp; Space klikon kur lëshohet |
| Alt+shkronja | Merr tastierën dhe e shtyp, nga kudo në kutinë e dialogut |
| Left, Up, Right, Down | Tastiera kalon te butoni fqinj i rreshtit |

Klikimi vjen kur butoni i miut lëshohet mbi të. Këshilla e tij (tooltip) emërton tastet që e shtypin.

## Shihni edhe

- [`Button` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md), [Ngjarjet, komandat dhe tastet](../05-events-commands-keys.md)
