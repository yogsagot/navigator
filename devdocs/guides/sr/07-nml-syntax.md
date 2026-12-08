<!-- source: a4f4642c6a46 -->
# Језик `.nml`

Документ `.nml` декларише једну класу виџета: њена својства, њену децу и начин на који су распоређена, као и
једноредне реакције на догађаје. Изградња га претвара у Python (видите [Компоненте](08-components.md)). Синтакса се
заснива на увлачењу, као код Kivy-ја; модел је као у QML-у: стабло виџета чије су вредности својстава изрази који
остају ажурни.

## Цео документ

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

Одозго надоле: Python увози, документациони коментар `#:`, коренски блок који именује класу и њену основну класу,
једно декларисано својство, три реда која постављају својства која декларише основна класа, па троје деце, свако у
сопственом блоку.

## Лексичка правила

- Блокови се праве увлачењем, размацима. Табулатор је грешка.
- Ред који се завршава са `:`, без ичега после, отвара блок.
- Логички ред се наставља само док је нека заграда отворена, као у Python-у.
- `#` започиње коментар само када иза њега следи размак, крај реда или `:`, тако да је `#1e1e2e` у блоку `style:`
  боја.
- Редови `#:` непосредно изнад декларације, реда својства или детета представљају његову документацију. Генератор
  их преписује у Python који пише.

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

## Увози и коренски блок

Документ именује своје типове обичним Python редовима `from ... import ...`, који се дословно преписују у генерисани
модул. `import *` и `from __future__` се одбијају.

Заглавље коренског блока именује класу. `Name(Base):` изводи класу из увезене класе; само `Name:` изводи је из
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Коренски блок не прима `id`: у сваком изразу он је `root`.
- Пишите само `Banner:`, никада `Banner(Widget):`; именована основна класа мора бити увезена.
- Тип детета мора моћи да се направи без аргумената: блок детета се преводи у `Type(parent=self)`.

## Деца и id-ови

Заглавље које почиње великим словом унутар блока је виџет-дете. `id` га чини атрибутом корена, доступним из сваког
израза у документу и из Python половине.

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

- Id је јединствен у документу и не сме да заклања својство корена (`name` је `Widget.name`, па се одбија).
- У Python-у је дете `prompt.query`.

## Редови својстава

`name: expression` поставља својство. Израз који чита било шта реактивно постаје **везивање** (binding): поново се
израчунава кад год се промени оно што је прочитао.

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

Имена у изразу разрешавају се овим редом:

| Име | Значи |
|---|---|
| `self` | виџет на коме је ред |
| `parent` | родитељ тог виџета |
| `root` | компонента коју документ декларише |
| својство самог виџета (`width`, `text`) | то својство |
| `id` | то дете корена |
| било шта друго | глобално име: уграђено или увезено |

Само име најпре значи сопствено својство виџета: под `Label`, `text` је натпис ознаке чак и ако постоји
`id: text`. Напишите `root.text` да бисте дошли до детета.

Ред који не чита ништа реактивно је обична додела (`width: 11`). Ред који чита увезени модул или објекат
(`SETTINGS.interface.clock`) бива везан, јер се то може променити.

## Једнократно постављање: `name = expression`

`=` уместо `:` израчунава израз једном, док се виџет гради, и додељује резултат. Користите га за својство које сам
виџет касније мења (путања панела, правоугаоник прозора), што би везивање забранило.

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

Додела преко живог везивања баца изузетак, тако да ништа што навигира неким својством не сме да га веже.

## Декларације

Пет директивних редова декларише ствари на класи корена. Сви су редови коренског блока.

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

- Вредности `property` су изрази; тип се закључује из подразумеване вредности.
- Вредности `style_property` су вредности табеле стилова, а не Python: `auto | none`, `0`, `true`.
- Циљеви `alias` су `id.attribute`, један ниво дубоко. Везивање додељено преко алијаса израчунава се у односу на
  виџет који дефинише алијас.
- `class` мора именовати атрибут који основна класа већ има, а његова вредност сме да користи само увозе.
- `event Submitted` даје класи ставку у `emits` и име руковаоца, `on_submitted`. Догађај који емитује Python
  половина декларише се уместо тога у Python-у, никада на оба места.

## Руковаоци

`on_<event>: statement` на виџету је једноредни руковалац (handler). Његов једини аргумент је `event`; он увек
троши догађај. `await` је дозвољен.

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

- Ред сме да обрађује само догађај који класа виџета емитује (`Button` емитује `ClickEvent`, дакле `on_click`).
- Све што је дуже од једне наредбе је метода у Python половини, коју ред позива.
- Да бисте из руковаоца покренули дијалог, предајте га методи `spawn`: `on_click: root.spawn(root.edit_link())`.
  Никада не чекајте (await) дијалог унутар руковаоца.

Свако дете са `id` добија и методу `on_<id>_<event>` за сваки догађај који његова класа емитује. Генерисана метода
не ради ништа; предефинишите је у Python половини:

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

Изричит ред `on_click:` на том детету замењује путању `on_browse_click`.

## Уграђени облик детета

Заглавље детета може да носи његова својства као именоване аргументе. Сваки постаје ред својства који представља,
тако да је резултат исти као у облику блока. Тело и даље може да следи.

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

У заглављу није дозвољено: `id=`, `on_*=` и блокови (`style`, `keys`, `anchors`, `when`). Коренски блок нема
уграђени облик.

## `style:`

Блок `style:` на било ком виџету је скуп декларација табеле стилова само за тај виџет. Проверава се при изградњи;
`$variables` се разрешавају када програм ради. Видите [Табеле стилова](06-stylesheets.md).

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

Само на корену: табела тастера компоненте, спецификација тастера у наредбу.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` је акорд: два тастера један за другим. Видите [Догађаји, наредбе и тастери](05-events-commands-keys.md).

## `commands:`

Само на корену: наредбе које ова компонента обрађује, по једна наредба (statement) за сваку. Редови `enabled:` и
`checked:` под наредбом кажу када може да се изврши и да ли је мени означава квачицом.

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

Сваки ред се преводи у методу којој се наредба испоручује (`on_zoom_window`, `on_clear`). Руковалац коме је потребно
више од једне наредбе (statement), или који мора да одбије наредбу, остаје у Python-у.

## `anchors:`

Где виџет стоји, изражено ивицама. Изградња их претвара у везивања за `x`/`y`/`width`/`height`.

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

| Кључ | Значи |
|---|---|
| `left`, `top` | одмак од почетне ивице родитеља |
| `right`, `bottom` | одмак од крајње ивице родитеља; сам, виџет задржава своју величину |
| `after: id + gap`, `below: id + gap` | толико иза крајње ивице суседа |
| `before: id + gap`, `above: id + gap` | толико испред почетне ивице суседа |
| почетак и крај на једној оси | растеже се између њих |
| `fill: N` | сва четири одмака |
| `center: horizontal`, `vertical`, `both` | центрирано у родитељу |

Усидрена страна не може се уједно написати и као ред својства. Децу распореда (layout) поставља сам распоред и она
не примају сидра.

## Блокови `when`

`when CONDITION:` садржи редове својстава (и највише један блок `anchors:`) који замењују сопствене редове виџета
док услов важи. Сваки ред који замењује мора бити написан и изван њега.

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

Више блокова `when`: побеђује први чији услов важи.

## Резервисана имена

- `self`, `root`, `parent` и `event` имају значење у сваком изразу; ниједан id, својство или увоз не сме да их
  узме.
- `when` је кључна реч; ниједно својство или id не сме тако да се зове.
- Све што генератор пише за себе почиње са `_`, тако да је свако друго име слободно.

## Натписи се преводе

Стринг литерал дат својствима `text`, `title`, `label_text`, `items` или `prompt` преводи се аутоматски и прати
промену језика. Стрингови других својстава (`key:`, `history_id:`) су имена и остају како су написани. Видите
[Превод и текст здесна налево](13-i18n.md).
