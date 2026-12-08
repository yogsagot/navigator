<!-- source: 6b5688c2e2ed -->
# İletişim kutuları ve denetim öğeleri

Bir iletişim kutusu bir [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)'dur: çerçeveli,
ortalanmış, kipli (modal) bir kutu; bir düğme sırası ve bir yanıtı vardır. Bu sayfa bir iletişim kutusu kurar, onu
çalıştırır ve verdiği yanıtı okur.

## İşaretlemede bir iletişim kutusu

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` kutunun boyutunu belirler; temel sınıf onu ortalar.
- `buttons:` satırı yoksa iletişim kutusu altta Tamam ve İptal düğmelerini gösterir.
- Tab, denetim öğelerini ağaç sırasıyla dolaşır; iletişim kutusunun kendi düğmeleri en sona gelir. Alt+harf,
  başlığında o harfi `~` ile işaretleyen denetim öğesine gider.

## Denetim öğeleri

| Denetim öğesi | Ne tutar |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` ile satır kaydırmalı; hiçbir zaman odak almaz |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | `~X~` harfi `link` öğesine odak veren bir başlık |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | tek satır metin, `value`; `password: True` yerine `*` gösterir |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | bir satırda bir `Label`, bir `InputLine` ve isteğe bağlı bir geçmiş düğmesi; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` bir bit kümesidir, *i* numaralı öğe için *i* numaralı bit |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` seçilen öğenin dizinidir |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` yayar |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` ve bir `cursor` |

Tek satırlık denetim öğeleri (`Label`, `InputLine`, `Field`, `StaticText`) varsayılan olarak bir satır
yüksekliğindedir; altlarına `height: 1` yazmayın.

### Geçmiş

Bir `Field` üzerindeki `history_id`, o kimliğe sahip alanlara daha önce yazılmış satırları açılır listede gösteren bir
`▐↓▌` düğmesi ekler. Tamam satırı kaydeder, İptal kaydetmez. Kimlikler, iletişim kutuları arasında paylaşılan düz
dizelerdir:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

Geçmiş yerine sabit bir liste için alanın `choices` özelliğini Python'dan atayın
(`self.target.choices = ["/", "/tmp"]`).

## Düğmeler

`buttons:` iletişim kutusunun gösterdiği düğme sırasını seçer:

| `buttons` | Sıra | Yanıtlar |
|---|---|---|
| `"ok"` | Tamam | `accept()` |
| `"ok-cancel"` (varsayılan) | Tamam, İptal | `accept()`, `None` |
| `"ok-cancel-help"` | Tamam, İptal, Yardım | yukarıdaki gibi |
| `"yes-no"` | Evet, Hayır | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Evet, Hayır, İptal | `True`, `False`, `None` |
| `"none"` | hiçbir şey | iletişim kutusunun kendi düğmeleri ne derse |

Başka düğmeler için: `buttons: "none"` yazın, kendi düğmelerinizi bir
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) içine koyun ve `buttons_row`
içinde listeleyin; böylece sekme sırasında en sona gelirler.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True`, odak nerede olursa olsun Enter'ın bastığı düğmedir.
- `command:` düğmenin bir tıklama yaymak yerine, tuşu gibi bir komut istemesini sağlar.
- `prompt` düğmelerin üstündeki iletidir; yalnızca boş olmadığı sürece görünür.

## Bir iletişim kutusunu çalıştırmak

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) iletişim kutusunu gösterir
ve kapandığında yanıtını döndürür. **Bir işleyici onu başlatır ve döner; hiçbir zaman onu beklemez (await)**, çünkü
işleyici iletişim kutusunu çizecek olan döngüyü tutmaktadır. Bunu denerseniz `execute()` istisna fırlatır.

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

Bir ileti kutusunun kendine ait bir belgeye ihtiyacı yoktur:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## Python'da kurulan, ekransız çalışan bir iletişim kutusu

Aynısı hiç işaretleme olmadan da çalışır. Bir iletişim kutusunun alt öğeleri kendilerine verilen geometriyi korur:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## Doğrulama

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid), Tamam iletişim kutusunu kapatmadan
önce sorulur. Kullanıcının yazdıklarıyla birlikte kutuyu açık tutmak için False döndürün; nedenini kendiniz söyleyin.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

Kapatılmadan (Esc, kapatma simgesi, dışarıya bir tıklama) önce sormak, bir pencerenin de sahip olduğu aynı çifttir:
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) ve
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) (bkz. [Pencereler ve
menüler](10-windows-and-menus.md#kapatmadan-önce-sormak)).

Python'dan [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) bir iletişim kutusunu
o yanıtla kapatır.

## Dört kural

- **Bir işleyici bir iletişim kutusunu başlatır; onu beklemez.** Önce `self.spawn(self.work())`, sonra `work` içinde
  `await dialog.execute()`.
- **Bir iletişim kutusunun geometrisi bağlıdır.** `width`/`height` değil, `modal_width`/`modal_height` atayın: sabit
  bir boyut, iletişim kutusu gösterildiğinde tam ekranla üzerine yazılır, temel sınıfın bağlamasının üzerine atama
  yapmak ise istisna fırlatır.
- **Türetilmiş bir iletişim kutusunun denetim öğeleri ağaçta temel sınıfın düğmelerinden sonra gelir.** `Dialog` kendi
  düğmelerini sekme sırasının sonuna taşır; kendi düğmeleri olan bir iletişim kutusu bunları `buttons_row` içinde
  listeler.
- **Efektler `__init__` içine değil, `mounted()` içine konur**, çünkü bir iletişim kutusu kapandığında ağaçtan sökülür
  ve bu, efektlerini ortadan kaldırır.

## Yerleşimler

Bir yerleşim (layout) alt öğelerini kendisi yerleştirir; bunlar `x`/`y`/`anchors` almaz. Her alt öğe, stil ipuçlarıyla
yer ister: `basis` (hücre sayısı), `grow` (kalan alandan payı, varsayılan 1).

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` ve `StackLayout` `navml/widgets/layout/` içinde
bulunur.
