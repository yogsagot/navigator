<!-- source: 2dc25dfcc489 -->
# PopupMenu

Кутия на меню, отворена самостоятелно, където и да е, която отговаря с избрания запис: `TMenuPopup` на Turbo Vision,
това, което DOS Navigator пускаше, за да предложи буквите на устройствата над панел. Изпълнява се както диалогов
прозорец: `execute()` връща избрания `MenuItem` или None при Esc.

![Изскачащо меню със заглавие „Go to“ и отворено до него подменю Recent](../../en/widgets/shots/popup-menu.svg)

Записите му не се нуждаят от команда: изскачащото меню отговаря с елемента, а извикващият действа според него.
Елемент, който все пак назовава команда, е сив, докато нищо не може да я изпълни.

## В маркирането

Записите са `SubMenu`, декларирано като всяко меню; изскачащото меню се създава и изпълнява от Python:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## В Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

Изпълнявайте го от задача, която обработчикът стартира, никога изчаквано в самия обработчик, и прочетете отговора:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## Свойства

Всички са на конструктора: `PopupMenu(menu, x, y, *, ...)`.

| Аргумент | По подразбиране | Какво е |
|---|---|---|
| `menu` | празно `SubMenu` | Записите. |
| `x`, `y` | `0`, `0` | Горният ляв ъгъл на кутията на екрана; връща се обратно на екрана, ако не би се събрала. |
| `current` | `-1` | Записът, избран при отварянето; -1 за първия, който може да бъде избран. |
| `title`, `footer` | `""` | Надписи в горната и долната рамка на кутията. |
| `behind` | `None` | Уиджетът, от чиято гледна точка се решава дали командата на даден запис е активна. |
| `keys` | `()` | Клавиши, които затварят кутията на избрания запис; `pressed` казва кой, `selected` къде. |
| `buttons` | `("left",)` | Бутоните на мишката, които избират; контекстното меню добавя `"right"`. |
| `submenu` | `None` | `(index, current)`: подменю на първата кутия, което да се отвори веднага, и записът му, който да се избере. |
| `hints` | `()` | Какво казва редът с клавиши, докато то е отворено, като двойки `(label, caption)`. |
| `help_topic` | `""` | Какво показва F1, когато избраният запис не назовава тема. |

След затварянето `selected` е индексът на записа, който е бил избран, а `pressed` е клавишът от `keys`, който го е
затворил, или None. Кутия, по-висока от екрана, се отрязва до него и се превърта.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Up, Down, Home, End | Движение, с прескачане на разделителите и превъртане в кръг |
| PgUp, PgDn | С височината на кутията, когато тя се превърта |
| Enter, отбелязаната буква | Избор; подменюто се отваря до записа си |
| Right, Left | Отваря избраното подменю; затваря горната кутия |
| Esc | Затваря горната кутия; последната отговаря с None |
| F1 | Помощ: `help_topic` на избрания запис |

Щракването избира това, върху което бутонът е отпуснат; натискане извън всички кутии затваря изскачащото меню.

## Вижте също

- [`PopupMenu` в справочника на библиотеката](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Прозорци и менюта](../10-windows-and-menus.md)
