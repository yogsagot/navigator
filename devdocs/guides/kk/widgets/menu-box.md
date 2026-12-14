<!-- source: ca7062c22550 -->
# MenuBox

Бір ашық мәзір: жақтаумен қоршалған, біреуі таңдалған жазбалар бағаны, Turbo Vision-ның `TMenuBox.Draw` сызатындай
сызылады. [MenuBar](menu-bar.md) оны өз жазуының астына ашады, ал [PopupMenu](popup-menu.md) оны кез келген жерде
ашады; `MenuBox` -- олар сызатын нәрсе, ол өз пернелерін қабылдамайды.

![«Edit» тақырыбы бар мәзір терезесі, екінші жазбасы таңдалған, біреуі сұр](../../en/widgets/shots/menu-box.svg)

Қолданба мәзір терезесін өзі сирек жасайды: ол [SubMenu](menu-bar.md#submenu-menuitem-және-menuline) жазады да, оны
мәзір жолағына немесе қалқымалы мәзірге аштырады. Пернетақтаны қабылдамайтын мәзірді, мысалы, алдын ала қарауды
сызу үшін оны тікелей жасаңыз.

## Белгілеуде

Мәзір терезесі көрсететіні -- `SubMenu` жазбалары; терезенің өзін оны ашатын виджет жасайды:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## Python-да

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` -- *menu* үшін терезе алатын `(width, height)`: ең кең жазба қосу алты, оның пернесі және
екі бос орын, ешқашан оннан кем емес; әр жазбаға бір жол және жақтауға екі жол. Бұдан қысқа ашылған терезе
айналады, жазбалар жасырылған жерде оның жақтауында `▲` және `▼` тұрады.

## Қасиеттер

| Атауы | Әдепкі | Бұл не |
|---|---|---|
| `menu` | `None` | Көрсетілетін `SubMenu`; конструктордың бірінші аргументі. |
| `current` | `-1` | Таңдалған жазба, `entries()` ішіндегі индекс; ешқайсысы болмаса -1. |
| `title` | `""` | Үстіңгі жақтаудың ортасындағы жазу; терезе оны сыйғызу үшін кеңейеді. |
| `footer` | `""` | Астыңғы жақтаудың ортасындағы жазу. |
| `behind` | `None` | Қай жазбалар қосулы екенін өз көзқарасымен шешетін виджет. |
| `shadow` | `True` | Ол Turbo Vision-ның көлеңкесін түсіреді. |

Жазба `disabled` болса немесе оның пәрменін `behind` тұрғысынан ешнәрсе орындай алмаса, сұр болады; қосулы
ауыстырғыш `√` белгісімен белгіленеді. Оның стильдер кестесіне арналған бөліктері: `MenuBox::item` және
`MenuBox::hotkey`, әрқайсысы `:selected` және `:disabled` күйлерімен.

## Пернелер

Жоқ: оны ашқан мәзір жолағы немесе қалқымалы мәзір `current` мәнін жылжытып, таңдауды жасайды. Олар оны
`step(delta)`, `move(delta)` және `page(delta)` арқылы бөлгіштерді өткізіп жіберіп жылжытады.

## Сондай-ақ қараңыз

- [`MenuBox` кітапхана анықтамалығында](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Терезелер мен мәзірлер](../10-windows-and-menus.md)
