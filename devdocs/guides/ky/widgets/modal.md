<!-- source: a743ccc0260b -->
# Modal

Жабылганга чейин бардык киргизүүнү кармаган, ортодо турган, рамкадагы туруктуу кутуча: ар бир [Dialog](dialog.md) ээ болгон рамка, аталыш жана жабуу белгиси, бирок баскычтарсыз жана жоопсуз. Аны бир нерсени көрсөтүп, код аркылуу алынып салынуучу кутуча үчүн колдонуңуз, мисалы «күтө туруңуз»; бир нерсе сураган ар кандай кутуча үчүн `Dialog` колдонуңуз.

![Каталогду окуп жатканын билдирген модалдык кутуча](../../en/widgets/shots/modal.svg)

## Белгилөөдө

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

Өлчөмү `modal_width` жана `modal_height` касиеттерине байланыштырылган, кутуча ортого жайгашат: `width` жана `height` эмес, ошолорду бериңиз, болбосо кутуча көрсөтүлгөндө бүт экранга чоюлат.

## Python'до

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Модалдык кутучада `execute()` жок: аны тиркеменин `overlay()` методу менен чыгарып, `close()` менен алып салыңыз. Ал ачык турганда анын сыртындагы баскычтар жана чыкылдатуулар эч нерсеге жетпейт, ал жабылганда фокус мурунку ордуна кайтат.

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

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `title` | `""` | Үстүңкү четтин ортосунда, эки жагында бирден боштук менен. |
| `modal_width`, `modal_height` | `50`, `10` | Ал сураган өлчөм; ал ортого жайгашат. |
| `closable` | `True` | `[■]` бурчу тартылабы жана аны чыкылдатуу кутучаны жабабы. |
| `first_focus` | `None` | Клавиатура биринчи бара турган башкаруу элементи, же Tab тартибиндеги биринчиси. |
| `help_topic` | `""` | Клавиатура ушул жерде турганда F1 эмнени көрсөтөт. |

Стиль касиеттери: `border` (демейки боюнча `double`) жана `::title`, `::icon` бөлүктөрү. Модалдык кутуча көлөкө түшүрөт.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Alt+тамга | Аталышында ошол тамга `~` менен белгиленген башкаруу элементин иштетет |

Tab жана Esc [Dialog](dialog.md) классыныкы; жөнөкөй модалдык кутуча аларды өз башкаруу элементтерине калтырат.

## Ошондой эле караңыз

- [`Modal` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
