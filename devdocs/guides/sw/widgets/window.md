<!-- source: 7ab097e11283 -->
# Window

Dirisha lenye fremu kwenye [Desktop](desktop.md) ambalo mtumiaji anaweza kukokota, kubadilisha ukubwa, kukuza na kufunga: `TWindow` ya Turbo Vision. Madirisha hupishana; lile la juu ndilo amilifu na lina kibodi.

![Dirisha lenye kichwa "Bookmarks" lenye orodha](../../en/widgets/shots/window.svg)

## Katika markup

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

Mstatili ni hali (state): kukokota, kubadilisha ukubwa na kukuza hukabidhi `x`, `y`, `width` na `height`, kwa hiyo zipe thamani za kuanzia kwa `=`, kamwe si ufungaji (binding).

## Katika Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Dirisha huonyeshwa kwa kulifungua kwenye eneo-kazi, ambalo hulipa namba, huliweka juu na hulipa kibodi:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `title` | `""` | Huonyeshwa katikati ya ukingo wa juu. |
| `number` | `0` | Nafasi yake katika Win+1 .. Win+9 na utepe wa madirisha; eneo-kazi huitoa. |
| `closable` | `True` | Kama ikoni ya `[■]` huchorwa na hulifunga. |
| `zoomable` | `True` | Kama ikoni ya `[↑]` huchorwa na kubofya mara mbili kwenye kichwa hukuza. |
| `resizable` | `True` | Kama kona ya chini kulia ni kishikio. |
| `tileable` | `True` | Kama *Dirisha > Vigae* na *Mporomoko* hulipanga. |
| `min_width`, `min_height` | `16`, `6` | Udogo zaidi ambao kubadilisha ukubwa kunaweza kulifanya. |
| `zoomed` | `False` | Linajaza eneo-kazi lote; hubadilishwa na `toggle_zoom()`, kamwe halifungwi. |
| `first_focus` | `None` | Kidhibiti ambacho kibodi huenda kila linapokuwa amilifu. |
| `local_menu` | `None` | Menyu ambayo kubofya kulia au Shift+F10 huifungua juu yake; tazama [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Kile F1 huonyesha wakati liko amilifu. |

Dirisha lenye kitu cha kupoteza hurudisha `True` kutoka `must_ask()` na huuliza katika `ask_to_close()`; ikoni ya kufunga, Ctrl+F4, *Funga yote* na kutoka kwenye programu hupitia hizo.

## Vitufe

Vitufe vya eneo-kazi hutenda kwenye dirisha amilifu:

| Kitufe | Hufanya nini |
|---|---|
| Ctrl+F5 | Ukubwa na kusogeza: mishale husogeza, Shift+mishale hubadilisha ukubwa, Enter huhifadhi, Esc hutendua |
| Alt+Z | Hukuza, au hurudi nyuma |
| F9, Shift+F9 | Dirisha linalofuata au lililotangulia |
| Ctrl+F4 | Hufunga |
| Alt+0 | Orodha ya madirisha ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Dirisha la namba hiyo |

Kukokota kichwa hulisogeza, kukokota kishikio hulibadilisha ukubwa, kubofya `[■]` hulifunga.

## Tazama pia

- [`Window` katika marejeo ya maktaba](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Madirisha na menyu](../10-windows-and-menus.md)
