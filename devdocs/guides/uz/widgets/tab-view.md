<!-- source: 3fe14bd186e9 -->
# TabView

Varaqlar qatori ortidagi sahifalar, bir vaqtda bitta sahifa koʻrsatiladi: bir nechta sozlamalar guruhini
saqlaydigan muloqot oynasi uchun. Har bir bola vidjet -- sahifa, uning varagʻi esa sahifaning `title` i bilan
nomlanadi. `TabPage` -- boshqa hech narsasi yoʻq sahifa: boshqaruv elementlari muloqot oynasining id larini
saqlaydigan sarlavhali konteyner.

![Uchta varaqli muloqot oynasi, General sahifasi koʻrsatilgan](../../en/widgets/shots/tab-view.svg)

## Belgilashda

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

Sahifaning birinchi qatori -- varaqlarning asos chizigʻi: uning boshqaruv elementlarini `y: 1` yoki undan pastdan
boshlab joylashtiring, xuddi birinchi qatori ramkasi boʻlgan muloqot oynasidagidek. Har bir id, qaysi sahifada
boʻlishidan qatʼi nazar, muloqot oynasiniki boʻladi (`dialog.temp.value`).

## Python da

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

Har qanday vidjet sahifa boʻla oladi: `title` xususiyatiga ega oʻz komponentingiz ham `TabPage` kabi ishlaydi.
Sahifalarni `tabs.select(index)` bilan almashtiring, hech qachon `current` ga qiymat berib emas: `select` boshqalarini
ham yashiradi va klaviaturani koʻchiradi.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `current` | `0` | Koʻrsatilgan sahifaning indeksi. Uni `select()` bilan oʻzgartiring. |
| `side` | `"top"` | `top`: sahifa ustida ramkali varaqlar; `left`: uning yonida varaqlar ustuni; `simple`: chiziq ustidagi oddiy sarlavhalar. |
| `tooltips` | `[]` | Har bir varaqning maslahati, sahifalar bilan bir tartibda. |
| `joins_frame` | `False` | Tasma uchlari ota-vidjet ramkasi ustida yotib, u bilan T shaklida tutashadimi. |
| `TabPage.title` | `""` | Sahifa varagʻidagi sarlavha. |

Uslub xususiyatlari: varaqlar va asos chizigʻi uchun `border` (`single`); qismlar `::tab`, `::selected`, `::arrow` va
`::current`.

| Metod | Nima qiladi |
|---|---|
| `select(index)` | Faqat *index* sahifasini koʻrsatish va unga klaviaturani berish |
| `pages` | Sahifalar, varaqlar tartibida |
| `page_of(widget)` | Vidjet joylashgan sahifa |

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Keyingi yoki oldingi sahifa, sahifaning istalgan joyidan (shuningdek Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Xuddi shunday, agar klaviatura turgan boshqaruv elementi ularni oʻzi olmasa |
| Left, Right, Home, End | Klaviatura tasmada boʻlganda: boshqa varaq |
| Tab | Tasmadan sahifaga, klaviatura oxirgi marta unda qayerda boʻlgan boʻlsa, oʻsha joyga |

Tasma muloqot oynasining Tab tartibida oxirgi boʻlib, uning tugmalaridan keyin keladi. Varaqni bosish uni tanlaydi;
sigʻmagan varaqlar `←` va `→` orasida aylantiriladi.

## Shuningdek qarang

- [`TabView` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
