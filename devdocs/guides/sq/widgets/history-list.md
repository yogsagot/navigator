<!-- source: 712ab3f62a2c -->
# HistoryList

Lista e rreshtave të shtypur më parë, e hapur poshtë mbi një rresht futjeje nga butoni `▐↓▌` pranë tij: `THistory`
dhe `THistoryWindow` të Turbo Vision. Ju vendosni butonin, një `History`; lista, një `HistoryList`, është ajo që ai
hap. Çdo buton që emërton të njëjtin `history_id` ndan një listë të vetme, të ruajtur në bazën e të dhënave nga një
seancë në tjetrën.

![Një kuti dialogu «Find» me historikun e hapur poshtë mbi rresht, kursori mbi elementin e dytë](../../en/widgets/shots/history-list.svg)

## Në shënjim

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Butoni shkon menjëherë pas rreshtit të tij dhe e emërton rreshtin me `link`. Një [Field](field.md) është një titull,
një rresht dhe ky buton në një: `history_id: "find"` në një fushë mjafton.

## Në Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` është depoja që përdor çdo buton: `add(id, text)` vendos një rresht në krye (një listë mban njëzet, më i riu
i pari), `entries(id)` lexon një listë, `remove` dhe `clear` harrojnë. Lista e figurës u hap poshtë nga
`History.open()`, siç bën Down në rresht. Kjo thirrje regjistroi fillimisht `on_key` të vetë rreshtit, ndaj lista hapet te
elementi i dytë, ai i mëparshmi.

Nuk duhet bërë asgjë më shumë që të mbahet mend çfarë shtypet: pranimi i kutisë së dialogut regjistron çdo rresht që ka
historik, dhe anulimi i saj nuk regjistron asgjë. Thirrni `button.record()` për ta bërë vetë.

### Në vend të saj, një listë e fiksuar

Një buton që merr `choices` hap poshtë ato në vend të historikut: një listë që jep programi, si përdoruesit të cilëve
mund t'u jepet një skedar. Nuk regjistron asgjë, hapet te elementi që rreshti mban tashmë, dhe shtypja kërkon në të.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Vetitë

`History`, butoni:

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), tekstin e të cilit mban mend dhe zëvendëson. |
| `history_id` | `""` | Cila listë; çdo buton që emërton të njëjtën id e ndan atë. |
| `choices` | `[]` | Një listë e fiksuar që hapet poshtë në vend të historikut, kur nuk është bosh. |

`store` është `HistoryStore` që lexon, `HISTORY` përveç kur një program jep një tjetër. `HistoryList` që hap poshtë
është një [ListViewer](list-viewer.md) një kolonë më i gjerë se rreshti nga secila anë dhe tetë rreshta i lartë, i
prerë brenda kufijve të kutisë së dialogut.

## Ngjarjet dhe tastet

| Tasti | Çfarë bën |
|---|---|
| Down në rresht, ose një klikim mbi `▐↓▌` | Regjistron rreshtin dhe hap poshtë listën |
| Enter, një klikim i dyfishtë | Vendos elementin në rresht, të përzgjedhur të tërë, që shtypja ta zëvendësojë |
| Esc | Mbyll listën; rreshti mbetet siç ishte |
| Del | Harron elementin nën kursor (vetëm te një historik) |
| Shtypja | Kërkon në një listë `choices`: elementi i parë që fillon kështu |

## Shihni edhe

- [`History` dhe `HistoryList` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Baza e të dhënave](../12-database.md)
