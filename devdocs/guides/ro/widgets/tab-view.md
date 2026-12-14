<!-- source: 3fe14bd186e9 -->
# TabView

Pagini în spatele unui rând de file, câte o pagină afișată pe rând: o casetă de dialog care conține mai multe grupuri de
setări. Fiecare copil este o pagină, iar fila sa poartă ca titlu proprietatea `title` a paginii. Un `TabPage` este
pagina care nu este nimic mai mult: un container cu titlu ale cărui controale păstrează id-urile casetei de dialog.

![O casetă de dialog cu trei file, cu pagina General afișată](../../en/widgets/shots/tab-view.svg)

## În marcaj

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

Primul rând al unei pagini este linia de bază a filelor: așezați-i controalele de la `y: 1` sau mai jos, ca într-o
casetă de dialog al cărei prim rând este cadrul ei. Fiecare id aparține casetei de dialog, indiferent pe ce pagină se
află (`dialog.temp.value`).

## În Python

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

Orice widget poate fi o pagină: o componentă proprie cu o proprietate `title` funcționează la fel de bine ca un
`TabPage`. Schimbați paginile cu `tabs.select(index)`, niciodată atribuind `current`: `select` le și ascunde pe celelalte
și mută tastatura.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `current` | `0` | Indexul paginii afișate. Schimbați-l cu `select()`. |
| `side` | `"top"` | `top`: file încadrate deasupra paginii; `left`: o coloană de file alături de ea; `simple`: titluri simple deasupra unei linii. |
| `tooltips` | `[]` | Indiciul fiecărei file, în pas cu paginile. |
| `joins_frame` | `False` | Dacă capetele benzii stau pe cadrul părintelui, întâlnindu-l în îmbinări în T. |
| `TabPage.title` | `""` | Titlul de pe fila paginii. |

Proprietăți de stil: `border` (`single`) pentru file și linia de bază; părțile `::tab`, `::selected`, `::arrow` și
`::current`.

| Metodă | Ce face |
|---|---|
| `select(index)` | Afișează doar pagina *index* și îi dă tastatura |
| `pages` | Paginile, în ordinea filelor |
| `page_of(widget)` | Pagina pe care se află un widget |

## Taste

| Tastă | Ce face |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Pagina următoare sau anterioară, de oriunde de pe o pagină (și Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | La fel, cu excepția cazului în care controlul care are tastatura le preia |
| Left, Right, Home, End | Cu tastatura pe banda filelor: altă filă |
| Tab | De pe bandă în pagină, acolo unde a fost ultima dată tastatura pe ea |

Banda vine ultima în ordinea Tab a casetei de dialog, după butoanele ei. Un clic pe o filă o selectează; filele care nu
încap se derulează între `←` și `→`.

## Vedeți și

- [`TabView` în referința bibliotecii](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` în referința bibliotecii](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
