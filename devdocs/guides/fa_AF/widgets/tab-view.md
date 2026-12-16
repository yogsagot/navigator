<!-- source: 3fe14bd186e9 -->
# TabView

صفحه‌هایی پشت ردیفی از زبانه‌ها، که در هر زمان یک صفحه نشان داده می‌شود: کادر گفتگویی که چند گروه تنظیمات را نگه می‌دارد. هر فرزند یک صفحه است و زبانه‌اش با `title` همان صفحه عنوان می‌گیرد. `TabPage` صفحه‌ای است که چیزی بیش از این نیست: نگه‌دارنده‌ای عنوان‌دار که کنترل‌هایش شناسه‌های کادر گفتگو را نگه می‌دارند.

![یک کادر گفتگو با سه زبانه، که صفحهٔ General آن نشان داده می‌شود](../../en/widgets/shots/tab-view.svg)

## در نشانه‌گذاری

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

نخستین ردیف یک صفحه خط پایهٔ زبانه‌هاست: کنترل‌هایش را از `y: 1` یا پایین‌تر بچینید، مانند کادر گفتگویی که نخستین ردیفش قاب آن است. هر شناسه، در هر صفحه‌ای که باشد، از آنِ کادر گفتگوست (`dialog.temp.value`).

## در Python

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

هر ویجتی می‌تواند یک صفحه باشد: مؤلفه‌ای از آنِ خود با یک ویژگی `title` به همان خوبی `TabPage` کار می‌کند. صفحه‌ها را با `tabs.select(index)` عوض کنید، هرگز با مقدار دادن به `current`: `select` دیگر صفحه‌ها را نیز پنهان می‌کند و صفحه‌کلید را جابه‌جا می‌کند.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `current` | `0` | اندیس صفحهٔ نشان‌داده‌شده. با `select()` تغییرش دهید. |
| `side` | `"top"` | `top`: زبانه‌های جعبه‌ای بالای صفحه؛ `left`: ستونی از زبانه‌ها در کنار آن؛ `simple`: عنوان‌های ساده بالای یک خط. |
| `tooltips` | `[]` | راهنمای ابزار هر زبانه، هم‌گام با صفحه‌ها. |
| `joins_frame` | `False` | این‌که دو سر نوار زبانه‌ها روی قاب والد بنشینند و با اتصال‌های T به آن برسند یا نه. |
| `TabPage.title` | `""` | عنوان روی زبانهٔ صفحه. |

ویژگی‌های سبک: `border` (`single`) برای زبانه‌ها و خط پایه؛ بخش‌های `::tab`، `::selected`، `::arrow` و `::current`.

| متد | کار آن |
|---|---|
| `select(index)` | فقط صفحهٔ *index* را نشان می‌دهد و صفحه‌کلید را به آن می‌دهد |
| `pages` | صفحه‌ها، به ترتیب زبانه‌ها |
| `page_of(widget)` | صفحه‌ای که یک ویجت روی آن است |

## کلیدها

| کلید | کار آن |
|---|---|
| Ctrl+PgDn، Ctrl+PgUp | صفحهٔ بعدی یا قبلی، از هر جای یک صفحه (نیز Ctrl+Tab، Ctrl+Shift+Tab) |
| PgDn، PgUp | همان، مگر آن‌که کنترلی که صفحه‌کلید را دارد آن‌ها را بگیرد |
| Left، Right، Home، End | وقتی صفحه‌کلید روی نوار زبانه‌هاست: زبانه‌ای دیگر |
| Tab | از نوار زبانه‌ها به درون صفحه، به جایی که صفحه‌کلید آخرین بار در آن بود |

نوار زبانه‌ها در ترتیب Tab کادر گفتگو آخر از همه می‌آید، پس از دکمه‌هایش. کلیک روی یک زبانه آن را انتخاب می‌کند؛ زبانه‌هایی که جا نمی‌شوند میان `←` و `→` پیمایش می‌شوند.

## همچنین ببینید

- [`TabView` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md)، [Dialog](dialog.md)، [StackLayout](stack-layout.md)
