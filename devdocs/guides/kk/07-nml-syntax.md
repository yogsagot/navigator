<!-- source: a4f4642c6a46 -->
# `.nml` тілі

`.nml` құжаты бір виджет класын жариялайды: оның қасиеттерін, еншілес виджеттерін және олардың қалай
орналасатынын, сондай-ақ оқиғаларға бір жолдық реакцияларды. Құрастыру оны Python-ға айналдырады (қараңыз:
[Компоненттер](08-components.md)). Синтаксис Kivy-дегідей шегіністерге негізделген; моделі QML-дікі: қасиет мәндері
үнемі өзекті болып тұратын өрнектер болатын виджеттер ағашы.

## Толық құжат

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

Жоғарыдан төмен қарай: Python импорттары, `#:` құжаттама түсіндірмесі, класты және оның базасын атайтын түбір блок,
жарияланған қасиет, базалық класс жариялаған қасиеттерді орнататын үш жол, содан кейін әрқайсысы жеке блок болатын
үш еншілес виджет.

## Лексикалық ережелер

- Блоктар шегініспен, бос орындармен жасалады. Табуляция — қате.
- Соңы `:` болатын, одан кейін ештеңе жоқ жол блок ашады.
- Логикалық жол Python-дағыдай тек жақша ашық тұрғанда ғана жалғасады.
- `#` одан кейін бос орын, жол соңы немесе `:` келгенде ғана түсіндірмені бастайды, сондықтан `style:` блогындағы
  `#1e1e2e` — түс.
- Жариялаудың, қасиет жолының немесе еншілес виджеттің тікелей үстіндегі `#:` жолдары — оның құжаттамасы.
  Генератор оларды өзі жазатын Python кодына көшіреді.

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

## Импорттар және түбір блок

Құжат өз типтерін генерацияланған модульге сол күйінде көшірілетін кәдімгі Python `from ... import ...` жолдарымен
атайды. `import *` және `from __future__` қабылданбайды.

Түбір блоктың басы класты атайды. `Name(Base):` импортталған кластан туындайды; жалаң `Name:`
[`Widget`](../../reference/navkit/widget.md#widget) класынан туындайды.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Түбір блок `id` қабылдамайды: әр өрнекте ол — `root`.
- Жалаң `Banner:` деп жазыңыз, ешқашан `Banner(Widget):` емес; аталған база импортталған болуы керек.
- Еншілес виджеттің типі аргументсіз құрастырылатын болуы керек: еншілес блок `Type(parent=self)` болып
  компиляцияланады.

## Еншілес виджеттер және id

Блок ішінде бас әріптен басталатын бас жол — еншілес виджет. `id` оны түбірдің атрибутына айналдырады, ол
құжаттағы әр өрнектен және Python жартысынан қолжетімді болады.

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

- id құжатта бірегей болады және түбірдің қасиетін көлеңкелемеуі керек (`name` — бұл `Widget.name`, сондықтан ол
  қабылданбайды).
- Python-да еншілес виджет — `prompt.query`.

## Қасиет жолдары

`name: expression` қасиетті орнатады. Реактивті бірдеңені оқитын өрнек **байлауға** айналады: ол оқыған нәрсе
өзгерген сайын қайта есептеледі.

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

Өрнектегі аттар мына ретпен шешіледі:

| Аты | Мағынасы |
|---|---|
| `self` | жол тұрған виджет |
| `parent` | сол виджеттің ата-анасы |
| `root` | құжат жариялайтын компонент |
| виджеттің өз қасиеті (`width`, `text`) | сол қасиет |
| `id` | түбірдің сол еншілес виджеті |
| кез келген басқа нәрсе | глобал ат: кірістірілген функция немесе импорт |

Жалаң ат ең алдымен виджеттің өз қасиетін білдіреді: `Label` астында `id: text` болса да, `text` — сол `Label`-дің
жазуы. Еншілес виджетке жету үшін `root.text` деп жазыңыз.

Реактивті ештеңе оқымайтын жол — қарапайым меншіктеу (`width: 11`). Импортталған модульді немесе объектіні оқитын
жол (`SETTINGS.interface.clock`) байланады, өйткені ол өзгеруі мүмкін.

## Бір рет орнату: `name = expression`

`:` орнына `=` өрнекті виджет құрастырылып жатқанда бір рет есептейді де, нәтижені меншіктейді. Мұны виджеттің өзі
кейін өзгертетін қасиет үшін пайдаланыңыз (панельдің жолы, терезенің тіктөртбұрышы), оны байлау тыйым салар еді.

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

Белсенді байлаудың үстінен мән меншіктеу ерекше жағдай лақтырады, сондықтан қасиетті шарлайтын кез келген нәрсе
оны байламауы керек.

## Жариялаулар

Бес директива жолы түбірдің класында бір нәрселерді жариялайды. Барлығы — түбір блоктың жолдары.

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

- `property` мәндері — өрнектер; тип әдепкі мәннен анықталады.
- `style_property` мәндері — Python емес, стильдер кестесінің мәндері: `auto | none`, `0`, `true`.
- `alias` нысандары — `id.attribute`, бір деңгей тереңдікте. Бүркеншік ат арқылы меншіктелген байлау бүркеншік атты
  жариялаған виджетке қатысты есептеледі.
- `class` базалық класта бұрыннан бар атрибутты атауы керек, ал оның мәні тек импорттарды пайдалана алады.
- `event Submitted` класқа `emits` жазбасын және `on_submitted` өңдеуіш атын береді. Python жартысы жіберетін оқиға
  оның орнына Python-да жарияланады, ешқашан екеуінде де емес.

## Өңдеуіштер

Виджеттегі `on_<event>: statement` — бір жолдық өңдеуіш. Оның жалғыз аргументі — `event`; ол оқиғаны әрқашан
тұтынады. `await` рұқсат етіледі.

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

- Жол тек виджеттің класы жіберетін оқиғаны ғана өңдей алады (`Button` `ClickEvent` жібереді, сондықтан
  `on_click`).
- Бір нұсқаулықтан ұзын кез келген нәрсе — Python жартысындағы әдіс, оны жол шақырады.
- Өңдеуіштен диалог терезесін бастау үшін оны `spawn`-ға беріңіз: `on_click: root.spawn(root.edit_link())`.
  Өңдеуіш ішінде диалог терезесін ешқашан күтпеңіз (await).

`id` бар әр еншілес виджет оның класы жіберетін әр оқиға үшін `on_<id>_<event>` әдісін де алады. Генерацияланғаны
ештеңе істемейді; оны Python жартысында қайта анықтаңыз:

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

Сол еншілес виджеттегі айқын `on_click:` жолы `on_browse_click` бағытын алмастырады.

## Еншілес виджеттің кірістірілген түрі

Еншілес виджеттің басы өз қасиеттерін кілт сөз аргументтері ретінде алып жүре алады. Әрқайсысы өзі білдіретін
қасиет жолына айналады, сондықтан нәтиже блок түріндегімен бірдей. Одан кейін дене де келе алады.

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

Басында рұқсат етілмейтіндер: `id=`, `on_*=` және блоктар (`style`, `keys`, `anchors`, `when`). Түбір блоктың
кірістірілген түрі жоқ.

## `style:`

Кез келген виджеттегі `style:` блогы — тек сол виджетке арналған стильдер кестесінің жариялаулар жиыны. Ол
құрастыру кезінде тексеріледі; `$variables` бағдарлама жұмыс істеп тұрғанда шешіледі. Қараңыз:
[Стильдер кестелері](06-stylesheets.md).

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

Тек түбірде: компоненттің пернелер кестесі, перне спецификациясынан пәрменге.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` — аккорд: кезекпен басылатын екі перне. Қараңыз:
[Оқиғалар, пәрмендер және пернелер](05-events-commands-keys.md).

## `commands:`

Тек түбірде: осы компонент өңдейтін пәрмендер, әрқайсысына бір нұсқаулық. Пәрмен астындағы `enabled:` және
`checked:` жолдары оның қашан орындала алатынын және мәзір оны белгілей ме, соны айтады.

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

Әр жол пәрмен жеткізілетін әдіске компиляцияланады (`on_zoom_window`, `on_clear`). Бірден көп нұсқаулық қажет
ететін немесе пәрменнен бас тартуы тиіс өңдеуіш Python-да қалады.

## `anchors:`

Виджеттің қай жерде тұратыны, жиектер арқылы айтылады. Құрастыру оларды `x`/`y`/`width`/`height` байлауларына
айналдырады.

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

| Кілт | Мағынасы |
|---|---|
| `left`, `top` | ата-ананың бастапқы жиегінен шегініс |
| `right`, `bottom` | ата-ананың соңғы жиегінен шегініс; жалғыз болса, виджет өз өлшемін сақтайды |
| `after: id + gap`, `below: id + gap` | көрші виджеттің соңғы жиегінен сонша әрі |
| `before: id + gap`, `above: id + gap` | көрші виджеттің бастапқы жиегіне сонша жетпей |
| бір осьтегі бастапқы және соңғы жиек | олардың арасында созылады |
| `fill: N` | барлық төрт шегініс |
| `center: horizontal`, `vertical`, `both` | ата-ананың ортасында |

Зәкірленген жақты қасиет жолы ретінде де жазуға болмайды. Орналасудың (layout) еншілес виджеттерін орналасудың өзі
орналастырады, олар зәкір қабылдамайды.

## `when` блоктары

`when CONDITION:` шарт орындалып тұрғанда виджеттің өз жолдарын алмастыратын қасиет жолдарын (және ең көбі бір
`anchors:` блогын) ұстайды. Ол алмастыратын әр жол оның сыртында да жазылуы керек.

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

Бірнеше `when` блогы болса: шарты орындалатын біріншісі жеңеді.

## Сақталған аттар

- `self`, `root`, `parent` және `event` әр өрнекте бір мағына береді; оларды ешбір id, қасиет немесе импорт ала
  алмайды.
- `when` — кілт сөз; ешбір қасиет немесе id осылай аталмауы керек.
- Генератор өзі үшін жазатын барлық нәрсе `_` таңбасынан басталады, сондықтан кез келген басқа ат бос.

## Жазулар аударылады

`text`, `title`, `label_text`, `items` немесе `prompt` қасиетіне берілген жол литералы автоматты түрде аударылады
және тіл ауысқанда соған ілеседі. Басқа қасиеттердің жолдары (`key:`, `history_id:`) — аттар, олар жазылғандай
қалады. Қараңыз: [Аударма және оңнан солға жазылатын мәтін](13-i18n.md).
