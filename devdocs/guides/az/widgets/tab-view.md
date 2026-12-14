<!-- source: 3fe14bd186e9 -->
# TabView

Tablar sırasının arxasındakı səhifələr, eyni anda bir səhifə göstərilir: bir neçə parametr qrupunu saxlayan dialoq
üçün. Hər uşaq element səhifədir və onun tabının başlığı səhifənin `title`-ıdır. `TabPage` bundan artıq heç nə
olmayan səhifədir: idarəetmə elementləri dialoqun id-lərini saxlayan, başlıqlı konteyner.

![Üç tabı olan dialoq, General səhifəsi göstərilir](../../en/widgets/shots/tab-view.svg)

## Nişanlamada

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

Səhifənin ilk sətri tabların əsas xəttidir: onun idarəetmə elementlərini `y: 1`-dən və ya daha aşağıdan düzün, ilk
sətri çərçivəsi olan dialoqda olduğu kimi. Hər id hansı səhifədə olmasından asılı olmayaraq dialoqundur
(`dialog.temp.value`).

## Python-da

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

İstənilən vidcet səhifə ola bilər: `title` xassəsi olan öz komponentiniz `TabPage` qədər yaxşı işləyir. Səhifələri
`current`-ə qiymət mənimsətməklə deyil, `tabs.select(index)` ilə dəyişin: `select` digərlərini də gizlədir və
klaviaturanı köçürür.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `current` | `0` | Göstərilən səhifənin indeksi. Onu `select()` ilə dəyişin. |
| `side` | `"top"` | `top`: səhifənin üstündə çərçivəli tablar; `left`: yanında tablar sütunu; `simple`: xəttin üstündə sadə başlıqlar. |
| `tooltips` | `[]` | Hər tabın ipucu, səhifələrlə uyğun sırada. |
| `joins_frame` | `False` | Zolağın uclarının valideynin çərçivəsi üzərində olub-olmadığı, onunla T birləşmələrində qovuşaraq. |
| `TabPage.title` | `""` | Səhifənin tabındakı başlıq. |

Üslub xassələri: tablar və əsas xətt üçün `border` (`single`); hissələr `::tab`, `::selected`, `::arrow` və
`::current`.

| Metod | Nə edir |
|---|---|
| `select(index)` | Yalnız *index* səhifəsini göstərmək və klaviaturanı ona vermək |
| `pages` | Səhifələr, tab sırası ilə |
| `page_of(widget)` | Vidcetin olduğu səhifə |

## Düymələr

| Düymə | Nə edir |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Səhifənin istənilən yerindən növbəti və ya əvvəlki səhifə (həmçinin Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Eyni şey, əgər klaviaturası olan idarəetmə elementi onları götürmürsə |
| Left, Right, Home, End | Klaviatura zolaqda olanda: başqa tab |
| Tab | Zolaqdan səhifəyə, klaviaturanın onda sonuncu olduğu yerə |

Zolaq dialoqun Tab sırasında sonuncudur, düymələrindən sonra. Taba klik onu seçir; sığmayan tablar `←` və `→`
arasında sürüşür.

## Həmçinin baxın

- [`TabView` kitabxana arayışında](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` kitabxana arayışında](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
