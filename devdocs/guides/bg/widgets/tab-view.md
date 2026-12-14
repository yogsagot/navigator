<!-- source: 3fe14bd186e9 -->
# TabView

Страници зад ред раздели, като се показва по една страница наведнъж: диалогов прозорец, който съдържа няколко групи
настройки. Всеки дъщерен уиджет е страница, а разделът ѝ носи като надпис `title` на страницата. `TabPage` е
страницата, която не е нищо повече: контейнер със заглавие, чиито контроли запазват id от диалоговия прозорец.

![Диалогов прозорец с три раздела, показана е страницата General](../../en/widgets/shots/tab-view.svg)

## В маркирането

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Първият ред на страницата е основната линия на разделите: разполагайте контролите ѝ от `y: 1` или по-ниско, както в
диалогов прозорец, чийто първи ред е рамката му. Всеки id е на диалоговия прозорец, на която и страница да е
(`dialog.temp.value`).

## В Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Всеки уиджет може да бъде страница: собствен компонент със свойство `title` работи толкова добре, колкото и
`TabPage`. Сменяйте страниците с `tabs.select(index)`, никога с присвояване на `current`: `select` също скрива
останалите и премества клавиатурата.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `current` | `0` | Индексът на показаната страница. Променяйте го със `select()`. |
| `side` | `"top"` | `top`: раздели в кутийки над страницата; `left`: колона от раздели до нея; `simple`: голи надписи над линия. |
| `tooltips` | `[]` | Подсказката на всеки раздел, в съответствие със страниците. |
| `joins_frame` | `False` | Дали краищата на лентата лежат върху рамката на родителя и се срещат с нея в Т-образни съединения. |
| `TabPage.title` | `""` | Надписът на раздела на страницата. |

Свойства на стила: `border` (`single`) за разделите и основната линия; части `::tab`, `::selected`, `::arrow` и
`::current`.

| Метод | Какво прави |
|---|---|
| `select(index)` | Показва само страница *index* и ѝ дава клавиатурата |
| `pages` | Страниците, в реда на разделите |
| `page_of(widget)` | Страницата, на която е даден уиджет |

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Следващата или предишната страница, от всяко място на страницата (също Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Същото, освен ако контролата с клавиатурата не ги поема |
| Left, Right, Home, End | Когато клавиатурата е на лентата: друг раздел |
| Tab | От лентата в страницата, там, където клавиатурата е била последно на нея |

Лентата е последна в реда за Tab на диалоговия прозорец, след бутоните му. Щракване върху раздел го избира;
разделите, които не се побират, се превъртат между `←` и `→`.

## Вижте също

- [`TabView` в справочника на библиотеката](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` в справочника на библиотеката](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
