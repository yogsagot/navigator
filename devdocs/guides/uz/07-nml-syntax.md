<!-- source: a4f4642c6a46 -->
# `.nml` tili

`.nml` hujjati bitta vidjet sinfini eʼlon qiladi: uning xususiyatlarini, bolalarini va ular qanday
joylashtirilishini, hodisalarga bir satrli javoblarni. Yigʻish (build) uni Python kodiga aylantiradi
([Komponentlar](08-components.md) haqida qarang). Sintaksis Kivy dagidek chekinishlarga asoslangan; model esa QML
niki: xususiyat qiymatlari doim dolzarb boʻlib turadigan ifodalardan iborat vidjetlar daraxti.

## Toʻliq hujjat

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

Yuqoridan pastga: Python importlari, `#:` hujjat izohi, sinf va uning asosiy sinfini nomlovchi ildiz blok, eʼlon
qilingan xususiyat, asosiy sinf eʼlon qilgan xususiyatlarni oʻrnatuvchi uch satr, keyin har biri oʻz blokiga ega
uchta bola.

## Leksik qoidalar

- Bloklar boʻsh joylar bilan chekinish orqali hosil qilinadi. Tabulyatsiya belgisi xatodir.
- `:` bilan tugab, undan keyin hech narsa boʻlmagan satr blok ochadi.
- Mantiqiy satr, Python dagidek, faqat qavs ochiq turgan paytda davom etadi.
- `#` faqat undan keyin boʻsh joy, satr oxiri yoki `:` kelsa izoh boshlaydi, shuning uchun `style:` blokidagi
  `#1e1e2e` rangdir.
- Eʼlon, xususiyat satri yoki bola ustida bevosita turgan `#:` satrlari uning hujjatidir. Generator ularni
  yozadigan Python kodiga koʻchiradi.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Importlar va ildiz blok

Hujjat oʻz turlarini oddiy Python `from ... import ...` satrlari bilan nomlaydi, ular generatsiya qilingan modulga
oʻzgarishsiz koʻchiriladi. `import *` va `from __future__` rad etiladi.

Ildiz blokning sarlavhasi sinfni nomlaydi. `Name(Base):` import qilingan sinfdan meros oladi; yalang `Name:` esa
[`Widget`](../../reference/navkit/widget.md#widget) dan meros oladi.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Ildiz blok `id` olmaydi: u har bir ifodada `root` dir.
- Yalang `Banner:` deb yozing, hech qachon `Banner(Widget):` emas; nomlangan asosiy sinf import qilingan boʻlishi
  kerak.
- Bolaning turi argumentlarsiz yaratiladigan boʻlishi kerak: bola blok `Type(parent=self)` ga kompilyatsiya
  qilinadi.

## Bolalar va id lar

Blok ichidagi bosh harf bilan boshlangan sarlavha -- bola vidjet. `id` uni ildizning atributiga aylantiradi, unga
hujjatdagi har bir ifodadan va Python yarmidan murojaat qilish mumkin boʻladi.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- id hujjatda yagona boʻladi va ildizning xususiyatini toʻsmasligi kerak (`name` bu `Widget.name`, shuning uchun
  u rad etiladi).
- Python da bola `prompt.query` boʻladi.

## Xususiyat satrlari

`name: expression` xususiyatni oʻrnatadi. Biror reaktiv narsani oʻqiydigan ifoda **bogʻlash** ga aylanadi: u
oʻqigan narsa oʻzgarganda qayta hisoblanadi.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Ifodadagi nomlar quyidagi tartibda aniqlanadi:

| Nom | Maʼnosi |
|---|---|
| `self` | satr turgan vidjet |
| `parent` | shu vidjetning otasi |
| `root` | hujjat eʼlon qilgan komponent |
| vidjetning oʻz xususiyati (`width`, `text`) | oʻsha xususiyat |
| `id` | ildizning oʻsha bolasi |
| boshqa har qanday narsa | global nom: oʻrnatilgan funksiya yoki import |

Yalang nom birinchi navbatda vidjetning oʻz xususiyatini bildiradi: `Label` ostida `text`, hatto `id: text` boʻlsa
ham, yorliqning sarlavhasidir. Bolaga murojaat qilish uchun `root.text` deb yozing.

Hech qanday reaktiv narsani oʻqimaydigan satr oddiy qiymat berishdir (`width: 11`). Import qilingan modul yoki
obyektni oʻqiydigan satr (`SETTINGS.interface.clock`) bogʻlanadi, chunki u oʻzgarishi mumkin.

## Bir marta oʻrnatish: `name = expression`

`:` oʻrniga `=` ifodani vidjet qurilayotganda bir marta hisoblaydi va natijani beradi. Uni vidjetning oʻzi
keyinroq oʻzgartiradigan xususiyat uchun ishlating (panel yoʻli, oyna toʻrtburchagi), bogʻlash buni taqiqlagan
boʻlardi.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Jonli bogʻlash ustidan qiymat berish istisno chiqaradi, shuning uchun xususiyat boʻylab harakatlanadigan har qanday
narsa uni bogʻlamasligi kerak.

## Eʼlonlar

Beshta direktiva satri ildiz sinfida narsalarni eʼlon qiladi. Ularning hammasi ildiz blok satrlari.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- `property` qiymatlari ifodalardir; tur standart qiymatdan aniqlanadi.
- `style_property` qiymatlari Python emas, uslublar jadvali qiymatlaridir: `auto | none`, `0`, `true`.
- `alias` maqsadlari `id.attribute` koʻrinishida, bir daraja chuqurlikda. Taxallus (alias) orqali berilgan
  bogʻlash taxallusni eʼlon qilgan vidjetga nisbatan hisoblanadi.
- `class` asosiy sinfda allaqachon mavjud atributni nomlashi kerak, uning qiymati esa faqat importlardan
  foydalanishi mumkin.
- `event Submitted` sinfga `emits` yozuvi va `on_submitted` ishlovchi nomini beradi. Python yarmi chiqaradigan
  hodisa ikkalasida emas, Python da eʼlon qilinadi.

## Ishlovchilar

Vidjetdagi `on_<event>: statement` -- bir satrli ishlovchi. Uning yagona argumenti `event`; u hodisani doim
isteʼmol qiladi. `await` ruxsat etilgan.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Satr faqat vidjet sinfi chiqaradigan hodisaga ishlov berishi mumkin (`Button` `ClickEvent` chiqaradi, shuning
  uchun `on_click`).
- Bir operatordan uzunroq har qanday narsa Python yarmidagi metod boʻlib, satr uni chaqiradi.
- Ishlovchidan muloqot oynasini ochish uchun uni `spawn` ga bering: `on_click: root.spawn(root.edit_link())`.
  Ishlovchi ichida hech qachon muloqot oynasini kutmang (await).

`id` ga ega har bir bola, uning sinfi chiqaradigan har bir hodisa uchun `on_<id>_<event>` metodini ham oladi.
Generatsiya qilingani hech narsa qilmaydi; uni Python yarmida qayta aniqlang:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Oʻsha boladagi aniq `on_click:` satri `on_browse_click` yoʻlining oʻrnini egallaydi.

## Bolaning qator ichidagi shakli

Bolaning sarlavhasi oʻz xususiyatlarini kalit soʻzli argumentlar sifatida olib yurishi mumkin. Ularning har biri
oʻzi ifodalagan xususiyat satriga aylanadi, shuning uchun natija blok shakli bilan bir xil. Undan keyin tana
baribir kelishi mumkin.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Sarlavhada ruxsat etilmaydi: `id=`, `on_*=` va bloklar (`style`, `keys`, `anchors`, `when`). Ildiz blokning
qator ichidagi shakli yoʻq.

## `style:`

Har qanday vidjetdagi `style:` bloki faqat shu vidjet uchun uslublar jadvali eʼlonlari toʻplamidir. U yigʻish
vaqtida tekshiriladi; `$variables` dastur ishlayotganda aniqlanadi. [Uslublar jadvallari](06-stylesheets.md)
haqida qarang.

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Faqat ildizda: komponentning tugmalar jadvali, tugma spetsifikatsiyasidan buyruqqa.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` -- akkord: navbat bilan ikki tugma. [Hodisalar, buyruqlar va tugmalar](05-events-commands-keys.md)
haqida qarang.

## `commands:`

Faqat ildizda: bu komponent ishlov beradigan buyruqlar, har biri bitta operator. Buyruq ostidagi `enabled:` va
`checked:` satrlari uni qachon bajarish mumkinligini va menyu unga belgi qoʻyish-qoʻymasligini aytadi.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Har bir satr buyruq yetkaziladigan metodga kompilyatsiya qilinadi (`on_zoom_window`, `on_clear`). Bir operatordan
koʻp narsa talab qiladigan yoki buyruqni rad etishi kerak boʻlgan ishlovchi Python da qoladi.

## `anchors:`

Vidjet qayerda turishi, chetlar orqali aytilgan. Yigʻish ularni `x`/`y`/`width`/`height` bogʻlashlariga
aylantiradi.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Kalit | Maʼnosi |
|---|---|
| `left`, `top` | otaning boshlangʻich chetidan chekinish |
| `right`, `bottom` | otaning oxirgi chetidan chekinish; yolgʻiz boʻlsa, vidjet oʻz oʻlchamini saqlaydi |
| `after: id + gap`, `below: id + gap` | qoʻshni vidjetning oxirgi chetidan shuncha keyin |
| `before: id + gap`, `above: id + gap` | qoʻshni vidjetning boshlangʻich chetiga shuncha yetmasdan |
| bitta oʻqda boshlanish va oxir | ular orasida choʻziladi |
| `fill: N` | toʻrttala chekinish |
| `center: horizontal`, `vertical`, `both` | otaning markazida |

Langar qilingan tomonni xususiyat satri sifatida ham yozib boʻlmaydi. Joylashuv (layout) bolalarini joylashuvning
oʻzi joylashtiradi va ular langar olmaydi.

## `when` bloklari

`when CONDITION:` xususiyat satrlarini (va koʻpi bilan bitta `anchors:` blokini) saqlaydi, ular shart bajarilib
turgan paytda vidjetning oʻz satrlari oʻrnini egallaydi. U almashtiradigan har bir satr uning tashqarisida ham
yozilgan boʻlishi kerak.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Bir nechta `when` bloki boʻlsa: sharti bajarilgan birinchisi yutadi.

## Band qilingan nomlar

- `self`, `root`, `parent` va `event` har bir ifodada maʼnoga ega; hech bir id, xususiyat yoki import ularni
  egallay olmaydi.
- `when` kalit soʻz; hech bir xususiyat yoki id shunday nomlanishi mumkin emas.
- Generator oʻzi uchun yozadigan hamma narsa `_` bilan boshlanadi, shuning uchun boshqa har qanday nom boʻsh.

## Sarlavhalar tarjima qilinadi

`text`, `title`, `label_text`, `items` yoki `prompt` ga berilgan satr literali avtomatik tarjima qilinadi va til
oʻzgarishiga ergashadi. Boshqa xususiyatlarning satrlari (`key:`, `history_id:`) nomlardir va yozilganicha qoladi.
[Tarjima va oʻngdan chapga yoziladigan matn](13-i18n.md) haqida qarang.
