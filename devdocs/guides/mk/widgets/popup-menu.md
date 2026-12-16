<!-- source: 2dc25dfcc489 -->
# PopupMenu

Кутија на мени отворена сама, каде било, што одговара со избраниот запис: `TMenuPopup` на Turbo Vision, она што DOS
Navigator го извршуваше за да ги понуди буквите на уредите над панелот. Се извршува како дијалог: `execute()` го
враќа избраниот `MenuItem` или None за Esc.

![Скокачко мени насловено „Go to“ со отворено подмени Recent покрај него](../../en/widgets/shots/popup-menu.svg)

Неговите записи не бараат команда: скокачкото мени одговара со ставката, а повикувачот постапува според неа.
Ставка што сепак именува команда е сива додека ништо не може да ја изврши.

## Во јазикот за означување

Записите се `SubMenu`, декларирано како секое мени; скокачкото мени се прави и извршува од Python:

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

## Во Python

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

Извршете го од задача што ракувачот ја стартува, никогаш не чекајте го внатре во ракувачот, и прочитајте го
одговорот:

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

## Својства

Сите се на конструкторот: `PopupMenu(menu, x, y, *, ...)`.

| Аргумент | Основно | Што е |
|---|---|---|
| `menu` | празно `SubMenu` | Записите. |
| `x`, `y` | `0`, `0` | Горниот лев агол на кутијата на екранот; се враќа на екранот ако не би се собрала. |
| `current` | `-1` | Записот избран кога се отвора; -1 за првиот што може да биде. |
| `title`, `footer` | `""` | Натписи во горната и долната рамка на кутијата. |
| `behind` | `None` | Виџетот од чијашто гледна точка се одлучува дали командата на записот е овозможена. |
| `keys` | `()` | Тастери што ја затвораат кутијата на избраниот запис; `pressed` кажува кој, `selected` каде. |
| `buttons` | `("left",)` | Копчињата на глушецот што избираат; контекстното мени додава `"right"`. |
| `submenu` | `None` | `(index, current)`: подмени на првата кутија што се отвора веднаш, и неговиот запис што се избира. |
| `hints` | `()` | Што кажува лентата со тастери додека е отворено, како парови `(label, caption)`. |
| `help_topic` | `""` | Што прикажува F1 кога избраниот запис не именува тема. |

Откако ќе се затвори, `selected` е индексот на записот што бил избран, а `pressed` тастерот од `keys` што го
затворил, или None. Кутија повисока од екранот се скратува на него и лизга.

## Тастери

| Тастер | Што прави |
|---|---|
| Up, Down, Home, End | Движење, со прескокнување на разделниците и вртење наоколу |
| PgUp, PgDn | Висината на кутијата, кога лизга |
| Enter, означената буква | Избира; подменито се отвора покрај својот запис |
| Right, Left | Го отвора избраното подмени; ја затвора горната кутија |
| Esc | Ја затвора горната кутија; последната одговара со None |
| F1 | Помош: `help_topic` на избраниот запис |

Клик го избира она на што е отпуштен; притисок надвор од сите кутии го затвора скокачкото мени.

## Видете исто така

- [`PopupMenu` во референцата за библиотеката](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Прозорци и менија](../10-windows-and-menus.md)
