<!-- source: 3fe14bd186e9 -->
# TabView

Өтмөктөр катарынын артындагы барактар, бир убакта бир барак көрсөтүлөт: бир нече топ жөндөөлөрдү кармаган диалог үчүн.
Ар бир бала — барак, анын өтмөгүнүн аталышы — барактын `title` мааниси. `TabPage` — андан башка эч нерсеси жок барак:
башкаруу элементтери диалогдун id'лерин сактаган, аталышы бар контейнер.

![Үч өтмөктүү диалог, анын General барагы көрсөтүлүүдө](../../en/widgets/shots/tab-view.svg)

## Белгилөөдө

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

Барактын биринчи катары — өтмөктөрдүн негизги сызыгы: анын башкаруу элементтерин `y: 1` же андан төмөн жайгаштырыңыз,
биринчи катары рамкасы болгон диалогдогудай. Ар бир id кайсы баракта болбосун диалогдуку (`dialog.temp.value`).

## Python'до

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

Каалаган виджет барак боло алат: `title` касиети бар өз компонентиңиз `TabPage` сыяктуу эле иштейт. Барактарды
`tabs.select(index)` менен алмаштырыңыз, эч качан `current` ыйгаруу менен эмес: `select` башкаларын да жашырат жана
клавиатураны жылдырат.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `current` | `0` | Көрсөтүлгөн барактын индекси. Аны `select()` менен өзгөртүңүз. |
| `side` | `"top"` | `top`: барактын үстүндө кутучалуу өтмөктөр; `left`: анын жанында өтмөктөр мамычасы; `simple`: сызыктын үстүндө жөнөкөй аталыштар. |
| `tooltips` | `[]` | Ар бир өтмөктүн кеңеши, барактар менен шайкеш. |
| `joins_frame` | `False` | Тилкенин учтары ата-эненин рамкасында жатып, ага T түрүндө кошулабы. |
| `TabPage.title` | `""` | Барактын өтмөгүндөгү аталыш. |

Стиль касиеттери: өтмөктөр жана негизги сызык үчүн `border` (`single`); бөлүктөр: `::tab`, `::selected`, `::arrow` жана
`::current`.

| Метод | Эмне кылат |
|---|---|
| `select(index)` | *index* барагын жалгыз көрсөтүү жана ага клавиатураны берүү |
| `pages` | Барактар, өтмөктөрдүн тартибинде |
| `page_of(widget)` | Виджет турган барак |

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Кийинки же мурунку барак, барактын каалаган жеринен (ошондой эле Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Ошол эле, эгер клавиатурасы бар башкаруу элементи аларды өзү албаса |
| Left, Right, Home, End | Клавиатура тилкеде болгондо: башка өтмөк |
| Tab | Тилкеден баракка, клавиатура анда акыркы жолу турган жерге |

Тилке диалогдун Tab тартибинде эң акырында, баскычтарынан кийин келет. Өтмөккө чыкылдатуу аны тандайт; батпаган
өтмөктөр `←` жана `→` ортосунда жылдырылат.

## Ошондой эле караңыз

- [`TabView` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
