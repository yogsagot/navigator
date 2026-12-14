<!-- source: 3fe14bd186e9 -->
# TabView

ٹیبز کی ایک قطار کے پیچھے صفحات، ایک وقت میں ایک صفحہ دکھائی دیتا ہے: ایسا ڈائیلاگ باکس جو ترتیبات کے کئی گروپ رکھتا ہے۔ ہر چائلڈ ایک صفحہ ہے، اور اس کے ٹیب کا کیپشن صفحے کا `title` ہوتا ہے۔ `TabPage` وہ صفحہ ہے جو اس سے زیادہ کچھ نہیں: ایک عنوان والا کنٹینر جس کے کنٹرولز ڈائیلاگ باکس کی ids رکھتے ہیں۔

![تین ٹیبز والا ایک ڈائیلاگ باکس، اس کا General صفحہ دکھائی دے رہا ہے](../../en/widgets/shots/tab-view.svg)

## مارک اپ میں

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

صفحے کی پہلی قطار ٹیبز کی بنیادی لکیر ہے: اس کے کنٹرولز `y: 1` یا اس سے نیچے سے رکھیں، جیسے اس ڈائیلاگ باکس میں جس کی پہلی قطار اس کا فریم ہو۔ ہر id ڈائیلاگ باکس کی ہے، چاہے وہ کسی بھی صفحے پر ہو (`dialog.temp.value`)۔

## Python میں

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

کوئی بھی ویجٹ صفحہ ہو سکتا ہے: `title` پراپرٹی والا اپنا کوئی کمپوننٹ بھی `TabPage` جتنا ہی کام کرتا ہے۔ صفحات `tabs.select(index)` سے بدلیں، کبھی `current` کو ویلیو دے کر نہیں: `select` دوسروں کو چھپاتا بھی ہے اور کی بورڈ بھی منتقل کرتا ہے۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `current` | `0` | دکھائے جانے والے صفحے کا انڈیکس۔ اسے `select()` سے بدلیں۔ |
| `side` | `"top"` | `top`: صفحے کے اوپر باکس والے ٹیبز؛ `left`: اس کے ساتھ ٹیبز کا ایک کالم؛ `simple`: ایک لکیر کے اوپر سادہ کیپشن۔ |
| `tooltips` | `[]` | ہر ٹیب کا ٹول ٹپ، صفحات کے ساتھ ترتیب میں۔ |
| `joins_frame` | `False` | کیا پٹی کے سرے پیرنٹ کے فریم پر پڑتے ہیں، اس سے T جوڑوں میں ملتے ہوئے۔ |
| `TabPage.title` | `""` | صفحے کے ٹیب پر کیپشن۔ |

اسٹائل پراپرٹیز: ٹیبز اور بنیادی لکیر کے لیے `border` (`single`)؛ حصے `::tab`، `::selected`، `::arrow` اور `::current`۔

| میتھڈ | یہ کیا کرتی ہے |
|---|---|
| `select(index)` | صرف صفحہ *index* دکھانا اور اسے کی بورڈ دینا |
| `pages` | صفحات، ٹیب کی ترتیب میں |
| `page_of(widget)` | وہ صفحہ جس پر کوئی ویجٹ ہے |

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Ctrl+PgDn، Ctrl+PgUp | اگلا یا پچھلا صفحہ، صفحے پر کہیں سے بھی (Ctrl+Tab، Ctrl+Shift+Tab بھی) |
| PgDn، PgUp | یہی، جب تک کی بورڈ والا کنٹرول انہیں خود نہ لے |
| Left، Right، Home، End | جب کی بورڈ پٹی پر ہو: دوسرا ٹیب |
| Tab | پٹی سے صفحے میں، وہاں جہاں اس پر کی بورڈ آخری بار تھا |

ڈائیلاگ باکس کی Tab ترتیب میں پٹی سب سے آخر میں آتی ہے، اس کے بٹنوں کے بعد۔ ٹیب پر کلک اسے منتخب کرتا ہے؛ جو ٹیبز نہ سمائیں وہ `←` اور `→` کے درمیان اسکرول ہوتے ہیں۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `TabView`](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [لائبریری حوالہ میں `TabPage`](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md)، [Dialog](dialog.md)، [StackLayout](stack-layout.md)
