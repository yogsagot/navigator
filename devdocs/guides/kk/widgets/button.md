<!-- source: c05477d6bb32 -->
# Button

Ортаға қойылған жазуы және жарты блокты көлеңкесі бар басылатын тіктөртбұрыш: DOS Navigator салатын түрдегі Turbo
Vision-ның `TButton`-ы. `►` және `◄` Enter басатын батырманы белгілейді. Басылғанда ол өзінің `command`-ын сұрайды
немесе шерту оқиғасын жібереді.

![Өрістің жанында Browse батырмасы, астында OK және Cancel бар диалог терезесі](../../en/widgets/shots/button.svg)

## Белгілеуде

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

Батырманың биіктігі екі жол (беті және көлеңкесі), ал ені бетінен бір бағанға артық. `on_click:` -- бір жолдық
өңдеуіш; ондай жол болмаса, `id`-сі бар еншілес виджетті шерту Python жартысына `on_<id>_click` болып жетеді:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python-да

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

Шерту оқиғасын жіберудің орнына пәрмен орындайтын батырма оны `command=` арқылы алады: пәрмен класы немесе данасы,
оны перне немесе мәзір тармағы сұрайтындай сұрайды.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `text` | `""` | Жазу, оны басатын әріпті белгілейтін бір `~A~` бөлігімен. |
| `default` | `False` | Enter бұл батырманы диалог терезесінің кез келген жерінен баса ма. Диалогқа біреу ғана. |
| `command` | `None` | Басылғанда сұралатын пәрмен класы немесе данасы; `None` болса, оның орнына шерту оқиғасы жіберіледі. |
| `flat` | `False` | Көлеңкесіз салынады, беті тіктөртбұрышты толтырады: жолдың жанындағы бір жолдық шағын батырма. |
| `down` | `False` | Басылған күйде салына ма: тінтуірдің немесе Space-тің астында ұсталып тұрғанда. |

## Оқиғалар мен пернелер

| Оқиға | Қашан |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, өз Alt+әрпі немесе шерту арқылы басылғанда және оның `command`-ы жоқ болғанда |

| Перне | Не істейді |
|---|---|
| Enter, Space | Батырманы басады; Space жіберілгенде шертеді |
| Alt+әріп | Диалогтың кез келген жерінен пернетақтаны алып, басады |
| Left, Up, Right, Down | Пернетақтаны қатардағы көрші батырмаға апарады |

Шерту оқиғасы тінтуір батырмасы оның үстінде жіберілгенде келеді. Оның қалқымалы кеңесі оны басатын пернелерді атайды.

## Сондай-ақ қараңыз

- [`Button` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md), [Оқиғалар, пәрмендер және пернелер](../05-events-commands-keys.md)
