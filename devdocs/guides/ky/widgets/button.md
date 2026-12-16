<!-- source: c05477d6bb32 -->
# Button

Ортосунда аталышы жана жарым блоктон көлөкөсү бар, басылуучу кутуча: DOS Navigator тарткандай Turbo Vision'дун `TButton` классы. `►` жана `◄` Enter баса турган баскычты белгилейт. Басылганда ал өзүнүн `command` буйругун сурайт же чыкылдатуу окуясын жөнөтөт.

![Талаанын жанында Browse баскычы, анын астында OK жана Cancel баскычтары бар диалог](../../en/widgets/shots/button.svg)

## Белгилөөдө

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

Баскыч эки сап бийик (бети жана көлөкөсү) жана бетинен бир мамыча кенен. `on_click:` бир саптык иштеткич; андай сап жок болсо, `id` берилген баладагы чыкылдатуу Python жарымына `on_<id>_click` болуп жетет:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python'до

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

Чыкылдатуу окуясын жөнөтүүнүн ордуна буйрук аткарган баскыч аны `command=` аркылуу алат: буйрук классы же анын нускасы, баскыч же меню пункту сурагандай эле суралат.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `text` | `""` | Аталыш; анда бир `~A~` бөлүгү баскычты басуучу тамганы белгилейт. |
| `default` | `False` | Enter бул баскычты диалогдун каалаган жеринен басабы. Диалогдо бирөө гана. |
| `command` | `None` | Басылганда сурала турган буйрук классы же нускасы; `None` болсо, анын ордуна чыкылдатуу окуясы жөнөтүлөт. |
| `flat` | `False` | Көлөкөсүз тартылат, бети тик бурчтукту толтурат: саптын жанындагы бир саптык кичинекей баскыч. |
| `down` | `False` | Басылган абалда тартылабы: чычкан же Space кармап турганда. |

## Окуялар жана баскычтар

| Окуя | Качан |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, анын Alt+тамгасы же чыкылдатуу менен басылганда, эгер анын `command` касиети жок болсо |

| Баскыч | Эмне кылат |
|---|---|
| Enter, Space | Аны басат; Space коё берилгенде чыкылдатат |
| Alt+тамга | Диалогдун каалаган жеринен клавиатураны алат жана басат |
| Left, Up, Right, Down | Клавиатураны катардагы коңшу баскычка өткөрөт |

Чыкылдатуу чычкандын баскычы анын үстүндө коё берилгенде келет. Анын кеңеши аны баса турган баскычтарды атайт.

## Ошондой эле караңыз

- [`Button` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md), [Окуялар, буйруктар жана баскычтар](../05-events-commands-keys.md)
