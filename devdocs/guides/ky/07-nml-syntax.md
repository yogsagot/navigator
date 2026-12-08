<!-- source: a4f4642c6a46 -->
# `.nml` тили

`.nml` документи бир виджет классын жарыялайт: анын касиеттерин, балдарын жана алардын кантип жайгашарын, ошондой эле
окуяларга бир саптык реакцияларды. Курулуш аны Python'го айлантат ([Компоненттер](08-components.md) барагын
караңыз). Синтаксис Kivy'дикиндей чегинүүгө негизделген; модели QML'дикиндей: касиеттеринин маанилери дайыма
жаңыланып турган туюнтмалар болгон виджеттердин дарагы.

## Толук документ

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

Жогорудан ылдый: Python импорттору, `#:` документация комментарийи, класс менен анын негизин атаган тамыр блогу,
жарыяланган бир касиет, негизги класс жарыялаган касиеттерди орноткон үч сап, анан ар бири өзүнчө блок болгон үч
бала.

## Лексикалык эрежелер

- Блоктор боштуктар менен чегинүү аркылуу түзүлөт. Табуляция -- ката.
- `:` менен бүтүп, андан кийин эч нерсе жок сап блок ачат.
- Логикалык сап Python'догудай кашаа ачык турганда гана улантылат.
- `#` андан кийин боштук, саптын аягы же `:` келгенде гана комментарий баштайт, ошондуктан `style:` блогундагы
  `#1e1e2e` -- түс.
- Жарыялоонун, касиет сабынын же баланын дал үстүндөгү `#:` саптары анын документациясы болот. Генератор аларды өзү
  жазган Python кодуна көчүрөт.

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

## Импорттор жана тамыр блогу

Документ өз типтерин кадимки Python'дун `from ... import ...` саптары менен атайт, алар түзүлгөн модулга өзгөрүүсүз
көчүрүлөт. `import *` жана `from __future__` четке кагылат.

Тамыр блогунун башы классты атайт. `Name(Base):` импорттолгон класстан туундуланат; жалаң `Name:`
[`Widget`](../../reference/navkit/widget.md#widget) классынан туундуланат.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Тамыр блогу `id` албайт: ар бир туюнтмада ал `root`.
- Жалаң `Banner:` деп жазыңыз, эч качан `Banner(Widget):` эмес; аталган негизги класс импорттолушу керек.
- Баланын тибин аргументсиз түзүүгө мүмкүн болушу керек: бала блогу `Type(parent=self)` болуп компиляцияланат.

## Балдар жана id'лер

Блоктун ичиндеги баш тамга менен башталган баш -- бала виджет. `id` аны тамырдын атрибуту кылат, документтин ар бир
туюнтмасынан жана Python жарымынан жеткиликтүү болот.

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

- id документте уникалдуу болот жана тамырдын касиетин жаап калбашы керек (`name` -- бул `Widget.name`, ошондуктан
  ал четке кагылат).
- Python'до бала -- `prompt.query`.

## Касиет саптары

`name: expression` касиетти орнотот. Реактивдүү бир нерсени окуган туюнтма **байланыштыруу** болуп калат: ал окуган
нерсе өзгөргөн сайын кайра эсептелет.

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

Туюнтмадагы аттар ушул тартипте чечилет:

| Аты | Мааниси |
|---|---|
| `self` | сап турган виджет |
| `parent` | ошол виджеттин ата-энеси |
| `root` | документ жарыялаган компонент |
| виджеттин өз касиети (`width`, `text`) | ошол касиет |
| `id` | тамырдын ошол баласы |
| калган баары | глобалдык ат: камтылган функция же импорт |

Жалаң ат биринчи кезекте виджеттин өз касиетин билдирет: `Label` астында `text` -- бул `id: text` болсо да энбелгинин
жазуусу. Балага жетүү үчүн `root.text` деп жазыңыз.

Реактивдүү эч нерсе окубаган сап -- жөнөкөй ыйгаруу (`width: 11`). Импорттолгон модулду же объектти окуган сап
(`SETTINGS.interface.clock`) байланыштырылат, анткени ал өзгөрүшү мүмкүн.

## Бир жолу орнотуу: `name = expression`

`:` ордуна `=` туюнтманы виджет курулуп жатканда бир жолу эсептеп, натыйжаны ыйгарат. Аны виджеттин өзү кийин
өзгөртө турган касиет үчүн колдонуңуз (панелдин жолу, терезенин тик бурчтугу), байланыштыруу буга тыюу салмак.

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

Жандуу байланыштыруунун үстүнө маани ыйгаруу өзгөчө кырдаал чыгарат, ошондуктан касиет боюнча жылган нерсе аны
байланыштырбашы керек.

## Жарыялоолор

Беш директива сабы тамырдын классында нерселерди жарыялайт. Алардын баары тамыр блогунун саптары.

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

- `property` маанилери -- туюнтмалар; тип демейки мааниден аныкталат.
- `style_property` маанилери Python эмес, стилдер таблицасынын маанилери: `auto | none`, `0`, `true`.
- `alias` максаттары -- `id.attribute`, бир гана деңгээл тереңдикте. Псевдоним аркылуу ыйгарылган байланыштыруу
  псевдоним жараткан виджетке карата эсептелет.
- `class` негизги класста мурунтан бар атрибутту аташы керек, ал эми анын мааниси импортторду гана колдоно алат.
- `event Submitted` класска `emits` жазуусун жана `on_submitted` иштеткичинин атын берет. Python жарымы жиберген
  окуя анын ордуна Python'до жарыяланат, эч качан экөөндө тең эмес.

## Иштеткичтер

Виджеттеги `on_<event>: statement` -- бир саптык иштеткич. Анын жалгыз аргументи -- `event`; ал окуяны дайыма
иштетилди деп эсептейт. `await` колдонууга болот.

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

- Сап виджеттин классы жиберген окуяны гана иштете алат (`Button` `ClickEvent` жиберет, ошондуктан `on_click`).
- Бир инструкциядан узунураак нерсе Python жарымындагы метод болот, аны сап чакырат.
- Иштеткичтен диалог ачуу үчүн аны `spawn` методуна бериңиз: `on_click: root.spawn(root.edit_link())`. Иштеткичтин
  ичинде диалогду эч качан күтпөңүз (await).

`id` бар ар бир бала ошондой эле анын классы жиберген ар бир окуя үчүн `on_<id>_<event>` методун алат. Түзүлгөнү эч
нерсе кылбайт; аны Python жарымында кайра аныктаңыз:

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

Ошол баладагы ачык `on_click:` сабы `on_browse_click` жолун алмаштырат.

## Баланын саптагы формасы

Баланын башы өз касиеттерин ачкыч сөз аргументтери катары ала алат. Ар бири өзү билдирген касиет сабына айланат,
ошондуктан натыйжа блок формасыныкындай эле болот. Андан кийин дагы эле дене келе алат.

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

Башта уруксат жок: `id=`, `on_*=` жана блоктор (`style`, `keys`, `anchors`, `when`). Тамыр блогунун саптагы формасы
жок.

## `style:`

Каалаган виджеттеги `style:` блогу -- ошол виджет үчүн гана стилдер таблицасынын жарыялоолор топтому. Ал курулуш
учурунда текшерилет; `$variables` программа иштеп жатканда чечилет. [Стилдер таблицалары](06-stylesheets.md)
барагын караңыз.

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

Тамырда гана: компоненттин баскычтар таблицасы, баскыч белгисинен буйрукка.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` -- аккорд: кезек менен басылган эки баскыч. [Окуялар, буйруктар жана
баскычтар](05-events-commands-keys.md) барагын караңыз.

## `commands:`

Тамырда гана: бул компонент иштеткен буйруктар, ар бирине бир инструкция. Буйруктун астындагы `enabled:` жана
`checked:` саптары ал качан аткарыла аларын жана меню аны белгилей турганын айтат.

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

Ар бир сап буйрук жеткирилген методго компиляцияланат (`on_zoom_window`, `on_clear`). Бирден ашык инструкция керек
болгон же буйруктан баш тартышы керек болгон иштеткич Python'до калат.

## `anchors:`

Виджет кайда турары, четтер аркылуу айтылган. Курулуш аларды `x`/`y`/`width`/`height` байланыштырууларына айлантат.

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

| Ачкыч | Мааниси |
|---|---|
| `left`, `top` | ата-эненин баштапкы четинен чегинүү |
| `right`, `bottom` | ата-эненин акыркы четинен чегинүү; жалгыз болсо, виджет өз өлчөмүн сактайт |
| `after: id + gap`, `below: id + gap` | бир туугандын акыркы четинен ошончо ары |
| `before: id + gap`, `above: id + gap` | бир туугандын баштапкы четине ошончо жетпей |
| бир октогу башы жана аягы | экөөнүн ортосунда созулат |
| `fill: N` | төрт чегинүүнүн баары |
| `center: horizontal`, `vertical`, `both` | ата-эненин ортосунда |

Анкерленген тарапты касиет сабы катары да жазууга болбойт. Жайгаштыруунун балдарын жайгаштыруу өзү жайгаштырат,
алар анкер албайт.

## `when` блоктору

`when CONDITION:` шарт аткарылып турганда виджеттин өз саптарын алмаштырган касиет саптарын (жана эң көп дегенде бир
`anchors:` блогун) камтыйт. Ал алмаштырган ар бир сап анын сыртында да жазылышы керек.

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

Бир нече `when` блогу болсо: шарты аткарылган биринчиси утат.

## Резервделген аттар

- `self`, `root`, `parent` жана `event` ар бир туюнтмада бир нерсени билдирет; эч бир id, касиет же импорт аларды
  ала албайт.
- `when` -- ачкыч сөз; эч бир касиет же id ушундай аталбашы керек.
- Генератор өзү үчүн жазган нерселердин баары `_` менен башталат, ошондуктан башка каалаган ат бош.

## Жазуулар которулат

`text`, `title`, `label_text`, `items` же `prompt` касиетине берилген сап литералы автоматтык түрдө которулат жана
тилдин алмашуусун ээрчийт. Башка касиеттердин саптары (`key:`, `history_id:`) -- аттар, жазылгандай калат.
[Котормо жана оңдон солго текст](13-i18n.md) барагын караңыз.
