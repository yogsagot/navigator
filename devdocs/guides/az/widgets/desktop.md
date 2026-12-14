<!-- source: 1c0cf3dcafd1 -->
# Desktop

Pəncərələrin yaşadığı qat: Turbo Vision-un `TDeskTop`-u, fonu olmadan. O, pəncərələrin sırasını saxlayır (ən
üstdəkinə klaviatura məxsusdur), onları 1-dən 9-a qədər nömrələyir və pəncərə əmrlərini icra edir: böyütmək,
növbəti, bağlamaq, düz düzmək, pilləli düzmək, siyahı. Masaüstü özü heç nə çəkmir, buna görə də pəncərələrin
arasında onun arxasında nə varsa görünür; burada bu, DOS Navigator-un masaüstü naxışıdır.

![Masaüstündə üst-üstə düşən iki pəncərə, ikincisi üstdə və aktivdir](../../en/widgets/shots/desktop.svg)

## Nişanlamada

Masaüstünün uşaq elementləri kimi elan edilmiş pəncərələr əvvəldən onun üzərində olur və sıra ilə nömrələnir;
sonuncusu üstdədir. Onların düzbucaqlıları istifadəçinin dəyişdirdiyi vəziyyətdir, buna görə də onlar `=` ilə
verilir, heç vaxt bağlanmır.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Masaüstünü pəncərələrin gedə biləcəyi yerə qoyun, adətən menyu zolağı ilə düymə zolağı arasındakı zolağı
dolduraraq; onun ölçüsünü onu yerləşdirən bağlayır, o kiçildikdə isə hər pəncərə yenidən onun üzərinə çəkilir.

## Python-da

`open()` pəncərəni üstə əlavə edir, onu nömrələyir və klaviaturanı ona verir:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Sonra, tətbiq işləyərkən:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Xassələr və metodlar

| Ad | Nədir |
|---|---|
| `active_window` | Klaviaturaya sahib olan ən üst pəncərə; boş masaüstündə `None`. Reaktivdir. |
| `open_windows` | Pəncərələr gəldikləri sırada, biri açılanda və ya bağlananda əvəz olunan kortej. Reaktivdir: onları sadalamaq üçün ona bağlayın. |
| `open(window)` | Pəncərəni üstə qoyur, nömrələyir və klaviaturanı ona verir. |
| `activate(window)` | Pəncərəni qaldırır və klaviaturanı ona sonuncu dəfə sahib olan idarəetmə elementinə qaytarır. |
| `close_window(window)` | Pəncərəni götürür; növbətisi aktivləşir və nömrələr sıxlaşır. |
| `windows()` | Pəncərələr, aşağıdan yuxarıya. |
| `window_numbered(n)` | *n* nömrəli pəncərə, əgər varsa. |
| `next_window()`, `previous_window()` | Növbəti və ya əvvəlki pəncərəni aktivləşdirir. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator-un *Pəncərə > Düz*, *Pilləli* və *Hamısını bağla* əmrləri. |

## Hadisələr və düymələr

| Hadisə | Nə vaxt |
|---|---|
| `OpenedEvent` | Tətbiq işləyərkən pəncərə açıldı. |
| `EmptiedEvent` | Sonuncu pəncərə bağlandı. |

| Düymə | Nə edir |
|---|---|
| Ctrl+F5 | Aktiv pəncərənin ölçüsünü dəyişir və ya onu yerindən tərpədir |
| Alt+Z | Aktiv pəncərəni böyüdür |
| F9, Shift+F9 | Növbəti və ya əvvəlki pəncərə |
| Ctrl+F4 | Aktiv pəncərəni bağlayır |
| Alt+0, Win+0 | Pəncərələrin siyahısı |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Həmin nömrəli pəncərə |

Düymələr masaüstünə aktiv pəncərənin öz uşaq elementlərindən sonra çatır, buna görə də pəncərə düyməni özü üçün
götürə bilər.

## Həmçinin baxın

- [`Desktop` kitabxana arayışında](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Pəncərələr və menyular](../10-windows-and-menus.md)
