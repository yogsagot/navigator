<!-- source: a4f4642c6a46 -->
# `.nml` хэл

`.nml` баримт нэг виджетийн классыг зарлана: түүний шинж чанарууд, хүүхэд виджетүүд ба тэдгээрийн байрлал, мөн үйл явдалд үзүүлэх нэг мөрт хариу үйлдлүүд. Бүтээлт (build) үүнийг Python болгон хувиргана ([Компонентууд](08-components.md)-ыг үзнэ үү). Синтакс нь Kivy-ийнх шиг догол мөрөнд суурилсан; загвар нь QML-ийнх: шинж чанаруудын утга нь үргэлж шинэчлэгдэж байдаг илэрхийллүүд болох виджетүүдийн мод.

## Бүтэн баримт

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

Дээрээс доош: Python-ий импортууд, `#:` баримтжуулах тайлбар, классыг болон түүний үндсэн классыг нэрлэсэн root блок, зарласан шинж чанар, үндсэн классын зарласан шинж чанаруудыг тохируулсан гурван мөр, дараа нь тус бүр өөрийн блоктой гурван хүүхэд виджет.

## Үгзүйн дүрэм

- Блокуудыг хоосон зайгаар догол мөр хийж үүсгэнэ. Tab тэмдэгт нь алдаа.
- Араас нь юу ч байхгүй `:`-ээр төгссөн мөр блок нээнэ.
- Логик мөр зөвхөн Python-ий нэгэн адил хаалт нээлттэй байх үед үргэлжилнэ.
- `#` нь араас нь хоосон зай, мөрийн төгсгөл эсвэл `:` байгаа үед л тайлбар эхлүүлдэг тул `style:` блок дахь `#1e1e2e` нь өнгө юм.
- Зарлал, шинж чанарын мөр эсвэл хүүхэд виджетийн шууд дээрх `#:` мөрүүд нь түүний баримтжуулалт юм. Үүсгэгч тэдгээрийг өөрийн бичдэг Python код руу хуулна.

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

## Импорт ба root блок

Баримт өөрийн төрлүүдийг ердийн Python-ий `from ... import ...` мөрүүдээр нэрлэх бөгөөд тэдгээр нь үүсгэсэн модуль руу үгчлэн хуулагдана. `import *` болон `from __future__`-ээс татгалзана.

Root блокийн толгой классыг нэрлэнэ. `Name(Base):` нь импортолсон классаас удамшина; зүгээр `Name:` нь [`Widget`](../../reference/navkit/widget.md#widget)-ээс удамшина.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Root блок `id` авдаггүй: илэрхийлэл бүрт энэ нь `root` юм.
- `Banner(Widget):` гэж хэзээ ч бичилгүй, зүгээр `Banner:` гэж бичнэ үү; нэрлэсэн үндсэн класс импортлогдсон байх ёстой.
- Хүүхэд виджетийн төрөл аргументгүйгээр үүсгэгдэх боломжтой байх ёстой: хүүхэд блок `Type(parent=self)` болж хөрвүүлэгдэнэ.

## Хүүхэд виджет ба id

Блок доторх том үсгээр эхэлсэн толгой нь хүүхэд виджет юм. `id` нь түүнийг root-ийн атрибут болгох бөгөөд баримтын илэрхийлэл бүрээс болон Python хагасаас хүрч болно.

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

- Id нь баримтад давтагдашгүй бөгөөд root-ийн шинж чанарыг халхлах ёсгүй (`name` нь `Widget.name` тул түүнээс татгалзана).
- Python-д хүүхэд виджет нь `prompt.query` юм.

## Шинж чанарын мөр

`name: expression` нь шинж чанарыг тохируулна. Аливаа реактив зүйл уншдаг илэрхийлэл **холболт** болно: уншсан зүйл нь өөрчлөгдөх бүрт дахин үнэлэгдэнэ.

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

Илэрхийлэл доторх нэрс дараах дарааллаар тодорхойлогдоно:

| Нэр | Утга |
|---|---|
| `self` | мөр байрлаж буй виджет |
| `parent` | тэр виджетийн эцэг |
| `root` | баримтын зарласан компонент |
| виджетийн өөрийн шинж чанар (`width`, `text`) | тэр шинж чанар |
| `id` | root-ийн тэр хүүхэд виджет |
| бусад бүх зүйл | глобал нэр: суурилагдсан функц эсвэл импорт |

Зүгээр нэр нь эхлээд виджетийн өөрийн шинж чанарыг заана: `Label` дотор `text` нь `id: text` байсан ч шошгын бичвэр юм. Хүүхэд виджет рүү хүрэхийн тулд `root.text` гэж бичнэ үү.

Реактив юу ч уншдаггүй мөр нь энгийн утга оноолт (`width: 11`). Импортолсон модуль эсвэл объект уншдаг мөр (`SETTINGS.interface.clock`) нь өөрчлөгдөж болох тул холбогдоно.

## Нэг удаа тохируулах: `name = expression`

`:`-ийн оронд `=` нь илэрхийллийг виджет бүтээгдэж байх үед нэг удаа үнэлж, үр дүнг онооно. Үүнийг виджет өөрөө дараа нь өөрчилдөг шинж чанарт (самбарын зам, цонхны тэгш өнцөгт) хэрэглэнэ үү, учир нь холболт үүнийг хориглоно.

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

Амьд холболтын дээгүүр утга оноох нь онцгой тохиолдол (exception) үүсгэдэг тул шинж чанараар шилжилт хийдэг аливаа зүйл түүнийг холбох ёсгүй.

## Зарлал

Таван удирдамж мөр root-ийн класс дээр зүйлсийг зарлана. Бүгд root блокийн мөрүүд.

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

- `property`-ийн утгууд нь илэрхийллүүд; төрөл нь анхдагч утгаас тодорхойлогдоно.
- `style_property`-ийн утгууд нь Python биш, загварын хүснэгтийн утгууд: `auto | none`, `0`, `true`.
- `alias`-ийн зорилт нь `id.attribute`, нэг түвшний гүнтэй. Өөр нэрээр (alias) оноосон холболт нь өөр нэрийг зарласан виджетийн хүрээнд үнэлэгдэнэ.
- `class` нь үндсэн класст аль хэдийн байгаа атрибутыг нэрлэх ёстой бөгөөд утга нь зөвхөн импортуудыг ашиглаж болно.
- `event Submitted` нь класст `emits`-ийн бичлэг болон `on_submitted` гэсэн боловсруулагчийн нэрийг өгнө. Python хагасын илгээдэг үйл явдлыг хоёуланд нь биш, Python-д зарлана.

## Боловсруулагч

Виджет дээрх `on_<event>: statement` нь нэг мөрт боловсруулагч юм. Түүний цорын ганц аргумент нь `event`; үйл явдлыг үргэлж хүлээн авна. `await` зөвшөөрөгдөнө.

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

- Мөр нь зөвхөн виджетийн классын илгээдэг үйл явдлыг боловсруулж болно (`Button` нь `ClickEvent` илгээдэг тул `on_click`).
- Нэг заавраас (statement) урт аливаа зүйл нь Python хагас дахь метод бөгөөд мөр түүнийг дуудна.
- Боловсруулагчаас харилцах цонх эхлүүлэхийн тулд түүнийг `spawn`-д өгнө үү: `on_click: root.spawn(root.edit_link())`. Боловсруулагч дотор харилцах цонхыг хэзээ ч await хийж болохгүй.

`id`-тай хүүхэд виджет бүр мөн түүний классын илгээдэг үйл явдал тус бүрд `on_<id>_<event>` метод авна. Үүсгэсэн метод юу ч хийхгүй; түүнийг Python хагаст дахин тодорхойлно уу:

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

Тэр хүүхэд виджет дээрх тодорхой `on_click:` мөр нь `on_browse_click` замыг орлоно.

## Хүүхэд виджетийн шугаман хэлбэр

Хүүхэд виджетийн толгой шинж чанаруудаа түлхүүр үгт аргумент байдлаар агуулж болно. Тус бүр нь өөрийн илэрхийлдэг шинж чанарын мөр болох тул үр дүн нь блок хэлбэртэй ижил. Араас нь бие үргэлжилж болно.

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

Толгой дээр зөвшөөрөгдөхгүй: `id=`, `on_*=`, болон блокууд (`style`, `keys`, `anchors`, `when`). Root блокт шугаман хэлбэр байхгүй.

## `style:`

Аливаа виджет дээрх `style:` блок нь зөвхөн тэр виджетэд зориулсан загварын хүснэгтийн зарлалуудын багц юм. Үүнийг бүтээх үед шалгадаг; `$variables` нь програм ажиллах үед тодорхойлогдоно. [Загварын хүснэгт](06-stylesheets.md)-ийг үзнэ үү.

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

Зөвхөн root дээр: компонентын товчны хүснэгт, товчны тодорхойлолтоос тушаал руу.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` нь хослол (chord): ээлжлэн дарах хоёр товч. [Үйл явдал, тушаал ба товч](05-events-commands-keys.md)-ийг үзнэ үү.

## `commands:`

Зөвхөн root дээр: энэ компонентын боловсруулдаг тушаалууд, тус бүр нэг заавартай. Тушаалын доорх `enabled:` болон `checked:` мөрүүд нь хэзээ гүйцэтгэж болох, цэс түүнийг тэмдэглэх эсэхийг хэлнэ.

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

Мөр бүр тушаал хүргэгддэг метод (`on_zoom_window`, `on_clear`) болж хөрвүүлэгдэнэ. Нэгээс олон заавар шаарддаг, эсвэл тушаалаас татгалзах ёстой боловсруулагч Python-д үлдэнэ.

## `anchors:`

Виджет хаана байрлахыг ирмэгүүдээр илэрхийлнэ. Бүтээлт тэдгээрийг `x`/`y`/`width`/`height` холболтууд болгоно.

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

| Түлхүүр | Утга |
|---|---|
| `left`, `top` | эцгийн эхлэх ирмэгээс доторх зай |
| `right`, `bottom` | эцгийн төгсөх ирмэгээс доторх зай; ганцаараа байвал виджет хэмжээгээ хадгална |
| `after: id + gap`, `below: id + gap` | ах дүү виджетийн төгсөх ирмэгээс тэр хэмжээгээр цааш |
| `before: id + gap`, `above: id + gap` | ах дүү виджетийн эхлэх ирмэгт тэр хэмжээгээр хүрэхгүй |
| нэг тэнхлэг дээр эхлэл ба төгсгөл | тэдгээрийн хооронд сунана |
| `fill: N` | дөрвөн доторх зай бүгд |
| `center: horizontal`, `vertical`, `both` | эцгийн голд |

Бэхлэгдсэн талыг шинж чанарын мөрөөр давхар бичиж болохгүй. Байрлалын (layout) хүүхэд виджетүүдийг байрлал өөрөө байршуулдаг тул тэд бэхэлгээ авахгүй.

## `when` блок

`when CONDITION:` нь нөхцөл биелж байх хугацаанд виджетийн өөрийн мөрүүдийг орлох шинж чанарын мөрүүдийг (мөн хамгийн ихдээ нэг `anchors:` блокийг) агуулна. Түүний орлох мөр бүр мөн түүний гадна бичигдсэн байх ёстой.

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

Хэд хэдэн `when` блок байвал нөхцөл нь биелсэн эхнийх нь давамгайлна.

## Нөөцлөгдсөн нэрс

- `self`, `root`, `parent` болон `event` нь илэрхийлэл бүрт тодорхой утгатай; ямар ч id, шинж чанар эсвэл импорт тэдгээрийг авч болохгүй.
- `when` нь түлхүүр үг; ямар ч шинж чанар эсвэл id ингэж нэрлэгдэж болохгүй.
- Үүсгэгчийн өөртөө зориулж бичдэг бүх зүйл `_`-ээр эхэлдэг тул бусад аливаа нэр чөлөөтэй.

## Бичвэрүүд орчуулагдана

`text`, `title`, `label_text`, `items` эсвэл `prompt`-д өгсөн мөр (string) литерал автоматаар орчуулагдаж, хэл солигдоход дагана. Бусад шинж чанаруудын мөрүүд (`key:`, `history_id:`) нь нэрс бөгөөд бичсэнээрээ үлдэнэ. [Орчуулга ба баруунаас зүүн тийш бичих текст](13-i18n.md)-ийг үзнэ үү.
