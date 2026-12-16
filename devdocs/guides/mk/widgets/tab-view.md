<!-- source: 3fe14bd186e9 -->
# TabView

Страници зад ред јазичиња, од кои се прикажува по една: дијалог што содржи неколку групи поставки. Секое дете е
страница, а нејзиното јазиче го носи натписот од `title` на страницата. `TabPage` е страницата што не е ништо
повеќе од тоа: насловен контејнер чиишто контроли ги задржуваат идентификаторите на дијалогот.

![Дијалог со три јазичиња, прикажана е неговата страница General](../../en/widgets/shots/tab-view.svg)

## Во јазикот за означување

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

Првиот ред на страницата е основната линија на јазичињата: распоредете ги нејзините контроли од `y: 1` или пониско,
како во дијалог чијшто прв ред е неговата рамка. Секој идентификатор е на дијалогот, на која страница и да е
(`dialog.temp.value`).

## Во Python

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

Секој виџет може да биде страница: сопствена компонента со својство `title` работи исто толку добро како `TabPage`.
Менувајте ги страниците со `tabs.select(index)`, никогаш со доделување на `current`: `select` ги крие и другите и
ја поместува тастатурата.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `current` | `0` | Индексот на прикажаната страница. Менувајте го со `select()`. |
| `side` | `"top"` | `top`: врамени јазичиња над страницата; `left`: колона јазичиња покрај неа; `simple`: голи натписи над линија. |
| `tooltips` | `[]` | Советот на секое јазиче, усогласено со страниците. |
| `joins_frame` | `False` | Дали краевите на лентата лежат на рамката на родителот и се спојуваат со неа во Т-споеви. |
| `TabPage.title` | `""` | Натписот на јазичето на страницата. |

Својства на стилот: `border` (`single`) за јазичињата и основната линија; делови `::tab`, `::selected`, `::arrow`
и `::current`.

| Метод | Што прави |
|---|---|
| `select(index)` | Ја прикажува само страницата *index* и ѝ ја дава тастатурата |
| `pages` | Страниците, по редоследот на јазичињата |
| `page_of(widget)` | Страницата на која е виџетот |

## Тастери

| Тастер | Што прави |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Следната или претходната страница, од каде било на страницата (исто и Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Истото, освен ако контролата што ја има тастатурата не ги зема |
| Left, Right, Home, End | Со тастатурата на лентата: друго јазиче |
| Tab | Од лентата во страницата, таму каде што последно била тастатурата на неа |

Лентата доаѓа последна во редоследот со Tab на дијалогот, по неговите копчиња. Клик на јазиче го избира; јазичињата
што не собираат лизгаат меѓу `←` и `→`.

## Видете исто така

- [`TabView` во референцата за библиотеката](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` во референцата за библиотеката](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
