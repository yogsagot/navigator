<!-- source: 1c0cf3dcafd1 -->
# Desktop

Қабате, ки тирезаҳо дар он зиндагӣ мекунанд: `TDeskTop`-и Turbo Vision, бе заминаи он. Он тартиби тирезаҳоро нигоҳ
медорад (тирезаи болоӣ клавиатураро дорад), онҳоро аз 1 то 9 рақамгузорӣ мекунад ва фармонҳои тирезаро иҷро
мекунад: калон кардан, навбатӣ, пӯшидан, паҳлӯ ба паҳлӯ, зинапоя, рӯйхат. Мизи корӣ худаш ҳеҷ чиз намекашад, бинобар
ин он чи дар паси он аст, байни тирезаҳо намоён мешавад; дар ин ҷо ин нақши мизи кории DOS Navigator аст.

![Ду тирезаи бо ҳам рӯйпӯшшуда дар мизи корӣ, дуюмӣ дар боло ва фаъол](../../en/widgets/shots/desktop.svg)

## Дар нишонагузорӣ

Тирезаҳое, ки ҳамчун фарзандони мизи корӣ эълон шудаанд, аз аввал дар он ҳастанд ва бо тартиб рақамгузорӣ
мешаванд; охиринашон дар боло аст. Росткунҷаҳои онҳо ҳолатест, ки корбар тағйир медиҳад, бинобар ин онҳо бо `=`
дода мешаванд, ҳеҷ гоҳ пайваст намешаванд.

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

Мизи кориро дар ҷое ҷойгир кунед, ки тирезаҳо метавонанд раванд, одатан тасмаи байни навори меню ва лавҳаи тугмаҳоро
пур карда; андозаи онро ҳар касе, ки онро ҷойгир мекунад, пайваст мекунад ва вақте ки он хурд мешавад, ҳар тиреза
ба он баргардонида мешавад.

## Дар Python

`open()` тирезаро дар боло илова мекунад, рақам медиҳад ва клавиатураро ба он медиҳад:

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

Сипас, вақте ки барнома кор мекунад:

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

## Хосиятҳо ва методҳо

| Ном | Чист |
|---|---|
| `active_window` | Тирезаи болоӣ, ки клавиатураро дорад; дар мизи кории холӣ `None`. Реактивӣ. |
| `open_windows` | Тирезаҳо бо тартиби омаданашон, кортежи (tuple) нав, вақте ки яке кушода ё пӯшида мешавад. Реактивӣ: барои рӯйхат кардани онҳо ба он пайваст кунед. |
| `open(window)` | Тирезаро ба боло мегузорад, рақам медиҳад ва клавиатураро ба он медиҳад. |
| `activate(window)` | Тирезаро ба боло мебарорад ва унсури идоракуниеро, ки охирон клавиатураи онро дошт, ба он бармегардонад. |
| `close_window(window)` | Тирезаро мебардорад; тирезаи навбатӣ фаъол мешавад ва рақамҳо пай дар пай мешаванд. |
| `windows()` | Тирезаҳо, аз поён ба боло. |
| `window_numbered(n)` | Тиреза бо рақами *n*, агар бошад. |
| `next_window()`, `previous_window()` | Тирезаи навбатӣ ё қаблиро фаъол мекунад. |
| `tile()`, `cascade()`, `close_all()` | *Тиреза > Паҳлӯ ба паҳлӯ*, *Зинапоя* ва *Ҳамаро пӯшидан*-и DOS Navigator. |

## Ҳодисаҳо ва тугмаҳо

| Ҳодиса | Кай |
|---|---|
| `OpenedEvent` | Ҳангоми кори барнома тиреза кушода шуд. |
| `EmptiedEvent` | Тирезаи охирин пӯшида шуд. |

| Тугма | Чӣ мекунад |
|---|---|
| Ctrl+F5 | Андоза ё ҷойи тирезаи фаъолро иваз мекунад |
| Alt+Z | Тирезаи фаъолро калон мекунад |
| F9, Shift+F9 | Тирезаи навбатӣ ё қаблӣ |
| Ctrl+F4 | Тирезаи фаъолро мепӯшад |
| Alt+0, Win+0 | Рӯйхати тирезаҳо |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Тиреза бо ҳамон рақам |

Тугмаҳо ба мизи корӣ пас аз фарзандони худи тирезаи фаъол мерасанд, бинобар ин тиреза метавонад якеро барои худ
гирад.

## Инчунин нигаред

- [`Desktop` дар маълумотномаи китобхона](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Тирезаҳо ва менюҳо](../10-windows-and-menus.md)
