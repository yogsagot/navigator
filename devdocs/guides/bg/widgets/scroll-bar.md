<!-- source: ced21dbcbf18 -->
# ScrollBar

Лента със стрелка на всеки край и плъзгач, който показва къде стои изгледът в нещо по-дълго от него: `TScrollBar` на
Turbo Vision. Тя е средство за мишката и никога не взема клавиатурата; клавишите са на изгледа до нея.
[ListViewer](list-viewer.md) вече има такава; тази страница е за ваш собствен изглед.

![Вертикална и хоризонтална лента за превъртане в диалогов прозорец](../../en/widgets/shots/scroll-bar.svg)

## В маркирането

**Лентата за превъртане изпраща събитие, вместо сама да се движи.** Щракване, влачене или колелцето на мишката
предизвиква `ScrollEvent`, който носи поисканата стойност; собственикът решава и мести лентата (и изгледа ѝ), като
задава `value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

Обвързаният `value` (`value: parent.top`) е обичайната форма: тогава обработчикът мести онова, с което е обвързан.

## В Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` иска същото от кода: изпраща събитие и не мести нищо.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` или `horizontal`. |
| `value` | `0` | Къде започва изгледът, от 0 до `maximum`. |
| `maximum` | `0` | Най-голямата стойност на `value`. Нула: няма какво да се превърта, цяла пътечка и без плъзгач. |
| `page` | `1` | Колко мести щракване върху пътечката и колко дълъг се изрисува плъзгачът. |
| `step` | `1` | Колко мести щракване върху стрелка. |

| Свойство на стила | По подразбиране | Какво е |
|---|---|---|
| `chars` | тези на терминала | От кои знаци се изрисуват стрелките, пътечката и плъзгачът. |

Частите ѝ са `arrow` и `thumb`, за да може стиловият лист да ги оцвети отделно от пътечката.

## Събития и мишката

| Събитие | Какво носи | Кога |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: къде потребителят е поискал да отиде | Щракване, влачене на плъзгача, колелцето на мишката |

- Натискане върху стрелка мести със `step`, върху пътечката — с `page`, и двете се повтарят, докато бутонът е задържан
  над натиснатата част.
- Натискане върху плъзгача го влачи: лентата взема мишката до отпускането.
- Колелцето на мишката мести с три стъпки на едно щракване.

## Вижте също

- [`ScrollBar` в справочника на библиотеката](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Събития, команди и клавиши](../05-events-commands-keys.md)
