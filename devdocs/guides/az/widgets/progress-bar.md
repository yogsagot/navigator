<!-- source: 78e589ee2582 -->
# ProgressBar

İş görüldükcə dolan zolaq: `total`-dan `value` qədər, DOS Navigator-un göstərici simvolları ilə çəkilir, görülmüş
hissə üçün `█`, qalanı üçün `▒`. Uzunluğu onu yerləşdirən nə deyirsə odur; yanındakı faiz və ya say sizin
yazacağınız şeydir.

![Faylları köçürən dialoq, zolağı beşdə iki dolub, altında 40%](../../en/widgets/shots/progress-bar.svg)

## Nişanlamada

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value` və `total`-u işi sayan nəyə bağlayın; bunlardan hər hansı biri dəyişəndə zolaq yenidən çəkilir.

## Python-da

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Axında (thread) görülən iş adi sahələrə hesabat verir; onları `value`-ya dövrdə (taymer və ya göndərilmiş hadisə
ilə) köçürün, heç vaxt axının özündən yox.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `value` | `0` | İşin nə qədər irəlilədiyi. |
| `total` | `0` | Nə qədər davam etdiyi. `0` və ya daha az içində heç nə olmayan işdir, bitmiş kimi göstərilir. |
| `fraction` | hesablanır | Nə qədərinin görüldüyü, 0-dan 1-ə qədər. |
| `percent` | hesablanır | Aşağı yuvarlaqlaşdırılmış tam faiz: yalnız bitdikdə 100. |

| Üslub xassəsi | Standart | Nədir |
|---|---|---|
| `chars` | `dos` | Simvollar: `dos` (`█▒`) və ya `ascii` (`#.`). |
| `::done` hissəsi | vidcetin üslubu | Görülmüş hissə, üslub cədvəli onu qalanından ayrıca rəngləsin deyə. |

Hündürlüyü standart olaraq bir sətirdir. Öz `tooltip`-i olmadıqda siçanı onun üzərində saxlamaq nə qədərinin
görüldüyünü, nə qədərdən və nəyin qaldığını dəqiq göstərir.

## Həmçinin baxın

- [`ProgressBar` kitabxana arayışında](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- Sonu bilinməyən iş üçün [Spinner](spinner.md)
- Axından hesabat vermək üçün [Hadisə dövrü](../02-event-loop.md)
