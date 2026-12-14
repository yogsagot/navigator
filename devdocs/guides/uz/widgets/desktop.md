<!-- source: 1c0cf3dcafd1 -->
# Desktop

Oynalar yashaydigan qatlam: Turbo Vision dagi `TDeskTop`, uning fonisiz. U oynalar tartibini saqlaydi (eng ustidagisi
klaviaturaga ega), ularni 1 dan 9 gacha raqamlaydi va oyna buyruqlarini bajaradi: kattalashtirish, keyingisi, yopish,
yonma-yon joylashtirish, zinapoya qilib joylashtirish, roʻyxat. Ish stoli oʻzi hech narsa chizmaydi, shuning uchun
uning orqasidagi narsa oynalar orasidan koʻrinadi; bu yerda bu DOS Navigator ning ish stoli naqshi.

![Ish stolida bir-birining ustiga tushgan ikki oyna, ikkinchisi ustda va faol](../../en/widgets/shots/desktop.svg)

## Belgilashda

Ish stolining bola vidjetlari sifatida eʼlon qilingan oynalar boshidanoq unda boʻladi va tartib boʻyicha
raqamlanadi; oxirgisi ustda turadi. Ularning toʻrtburchaklari foydalanuvchi oʻzgartiradigan holat, shuning uchun ular
`=` bilan beriladi, hech qachon bogʻlanmaydi.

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

Ish stolini oynalar boʻlishi mumkin boʻlgan joyga qoʻying, odatda menyu satri va tugmalar satri orasidagi tasmani
toʻldirib; uning oʻlchamini uni joylashtirgan vidjet bogʻlaydi, u kichrayganda esa har bir oyna yana uning ustiga
tortib olinadi.

## Python da

`open()` oynani ustga qoʻshadi, uni raqamlaydi va unga klaviaturani beradi:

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

Keyin, ilova ishlab turganda:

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

## Xususiyatlar va metodlar

| Nom | Nima u |
|---|---|
| `active_window` | Klaviaturaga ega eng ustki oyna; boʻsh ish stolida `None`. Reaktiv. |
| `open_windows` | Oynalar kelgan tartibida, bittasi ochilganda yoki yopilganda almashtiriladigan kortej. Reaktiv: ularni roʻyxatlash uchun unga bogʻlang. |
| `open(window)` | Oynani ustga qoʻyish, raqamlash va unga klaviaturani berish. |
| `activate(window)` | Oynani koʻtarish va unga klaviaturasi oxirgi marta boʻlgan boshqaruv elementini qaytarish. |
| `close_window(window)` | Oynani olib tashlash; keyingisi faollashadi va raqamlar zichlashadi. |
| `windows()` | Oynalar, pastdan yuqoriga. |
| `window_numbered(n)` | *n* raqamli oyna, agar bor boʻlsa. |
| `next_window()`, `previous_window()` | Keyingi yoki oldingi oynani faollashtirish. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator dagi Oyna > Yonma-yon, Zinapoya va Hammasini yopish. |

## Hodisalar va tugmalar

| Hodisa | Qachon |
|---|---|
| `OpenedEvent` | Ilova ishlab turganda oyna ochildi. |
| `EmptiedEvent` | Oxirgi oyna yopildi. |

| Tugma | Nima qiladi |
|---|---|
| Ctrl+F5 | Faol oynaning oʻlchamini oʻzgartirish yoki uni siljitish |
| Alt+Z | Faol oynani kattalashtirish |
| F9, Shift+F9 | Keyingi yoki oldingi oyna |
| Ctrl+F4 | Faol oynani yopish |
| Alt+0, Win+0 | Oynalar roʻyxati |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Shu raqamli oyna |

Tugmalar ish stoliga faol oynaning oʻz bola vidjetlaridan keyin yetib keladi, shuning uchun oyna tugmani oʻzi uchun
olib qolishi mumkin.

## Shuningdek qarang

- [`Desktop` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Oynalar va menyular](../10-windows-and-menus.md)
