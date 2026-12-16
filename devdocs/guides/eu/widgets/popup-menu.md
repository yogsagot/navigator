<!-- source: 2dc25dfcc489 -->
# PopupMenu

Bere kabuz, edonon irekitzen den menu-koadro bat, aukeratutako sarrerarekin erantzuten duena: Turbo Vision-en
`TMenuPopup`, DOS Navigator-ek panel baten gainean unitate-letrak eskaintzeko exekutatzen zuena. Elkarrizketa-koadro
batek bezala exekutatzen da: `execute()` metodoak aukeratutako `MenuItem` itzultzen du, edo None Esc sakatuz gero.

![«Go to» izenburuko laster-menu bat, Recent azpimenua ondoan irekita duela](../../en/widgets/shots/popup-menu.svg)

Bere sarrerek ez dute komandorik behar: laster-menuak sarrerarekin erantzuten du, eta deitzaileak horren arabera
jokatzen du. Komando bat izendatzen duen sarrera bat grisez ageri da ezerk exekuta ezin duen bitartean.

## Markaketan

Sarrerak `SubMenu` bat dira, beste edozein menu bezala deklaratua; laster-menua Pythonetik sortu eta exekutatzen da:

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

## Pythonen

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

Exekutatu kudeatzaileak abiarazten duen ataza batetik, inoiz ez kudeatzailearen barruan itxaronda (await), eta
irakurri erantzuna:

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

## Propietateak

Guztiak eraikitzailearenak dira: `PopupMenu(menu, x, y, *, ...)`.

| Argumentua | Lehenetsia | Zer den |
|---|---|---|
| `menu` | `SubMenu` huts bat | Sarrerak. |
| `x`, `y` | `0`, `0` | Koadroaren goiko ezkerreko izkina pantailan; bertara itzultzen da sartuko ez balitz. |
| `current` | `-1` | Irekitzean hautatutako sarrera; -1 hauta daitekeen lehenengoarentzat. |
| `title`, `footer` | `""` | Koadroaren goiko eta beheko markoko etiketak. |
| `behind` | `None` | Sarrera baten komandoa gaituta dagoen bere ikuspuntutik erabakitzen duen widgeta. |
| `keys` | `()` | Koadroa hautatutako sarreran ixten duten teklak; `pressed` propietateak zein den dio, `selected` propietateak non. |
| `buttons` | `("left",)` | Aukeratzen duten saguaren botoiak; testuinguru-menu batek `"right"` gehitzen du. |
| `submenu` | `None` | `(index, current)`: lehen koadroaren azpimenu bat berehala irekitzeko, eta hautatu beharreko bere sarrera. |
| `hints` | `()` | Tekla-barrak irekita dagoen bitartean dioena, `(label, caption)` bikote gisa. |
| `help_topic` | `""` | F1 teklak erakusten duena hautatutako sarrerak gairik izendatzen ez duenean. |

Itxi ondoren, `selected` hautatuta zegoen sarreraren indizea da eta `pressed` hura itxi zuen `keys` zerrendako tekla,
edo None. Pantaila baino altuagoa den koadro bat pantailaren neurrira mozten da eta korritu egiten du.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Up, Down, Home, End | Mugitu, bereizleak saltatuz eta muturretik bestera itzuliz |
| PgUp, PgDn | Koadro baten altuera, korritzen duenean |
| Enter, markatutako letra | Aukeratu; azpimenu bat bere sarreraren ondoan irekitzen da |
| Right, Left | Ireki hautatutako azpimenua; itxi goiko koadroa |
| Esc | Itxi goiko koadroa; azkenak None erantzuten du |
| F1 | Laguntza: hautatutako sarreraren `help_topic` |

Klik batek askatzen den lekukoa aukeratzen du; koadro guztietatik kanpoko sakatze batek laster-menua ixten du.

## Ikusi hauek ere

- [`PopupMenu` liburutegiaren erreferentzian](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Leihoak eta menuak](../10-windows-and-menus.md)
