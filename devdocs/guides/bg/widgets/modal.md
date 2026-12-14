<!-- source: a743ccc0260b -->
# Modal

Фиксирана, центрирана кутия с рамка, която задържа целия вход, докато не се затвори: рамката, заглавието и иконата за
затваряне, които има всеки [Dialog](dialog.md), без бутоните и отговора. Използвайте я за кутия, която показва нещо и
се маха от кода, например „моля, изчакайте“; използвайте `Dialog` за всичко, което пита.

![Модална кутия, която съобщава, че чете директория](../../en/widgets/shots/modal.svg)

## В маркирането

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

Размерът е обвързан с `modal_width` и `modal_height`, а кутията е центрирана: задавайте тях, никога `width` и
`height`, иначе кутията се разтяга на целия екран, когато бъде показана.

## В Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Модалната кутия няма `execute()`: поставете я с `overlay()` на приложението и я махнете с `close()`. Клавишите и
щракванията извън нея не достигат до нищо, докато е показана, а фокусът се връща там, където е бил, когато тя се
затвори.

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

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `title` | `""` | Центрирано на горния ръб, с по един интервал от двете страни. |
| `modal_width`, `modal_height` | `50`, `10` | Размерът, който иска; центрирана е. |
| `closable` | `True` | Дали ъгълът `[■]` се рисува и щракване върху него затваря кутията. |
| `first_focus` | `None` | Контролата, към която първо отива клавиатурата, или първата в реда на Tab. |
| `help_topic` | `""` | Какво показва F1, докато клавиатурата е тук. |

Свойства на стила: `border` (по подразбиране `double`) и частите `::title` и `::icon`. Модалната кутия хвърля сянка.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Alt+буква | Активира контролата, чийто надпис отбелязва тази буква с `~` |

Tab и Esc са на [Dialog](dialog.md); голата модална кутия ги оставя на контролите си.

## Вижте също

- [`Modal` в справочника на библиотеката](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
