<!-- source: 9c2100ae9b4a -->
# Tooltip

Vidcetin `tooltip`-inin göstərildiyi qutu: siçan ipucu olan vidcetin üzərində dayandıqda navkit onu göstəricinin
yanında göstərir və növbəti daxiletmədə götürür. Shift+F11 klaviaturanın olduğu yerin ipucunu göstərir: dayanmış
göstərici barədə xəbər verməyən terminal üçün və siçana əl uzatmayan hər kəs üçün. Mətni siz verirsiniz; qutunu
tətbiq düzəldir.

![İkinci seçim qutusu fokusda olan dialoq, onun ipucu altında göstərilib](../../en/widgets/shots/tooltip.svg)

## Nişanlamada

`tooltip` hər vidcetin xassəsidir, buna görə də vidcet harada elan edilirsə, orada bir sətirdir:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Klaster hər bənd üçün bir ipucu alır (`tooltips`); ipucu olmayan bənd klasterin öz `tooltip`-ini göstərir. İpucu
olmayan vidcet ipucu olan ən yaxın əcdadının dediyini göstərir.

## Python-da

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Şəkil ikinci seçim qutusunda Shift+F11 basılmasıdır: `app.show_focus_tooltip()` koddan eyni şeyi edir. Bir neçə şey
çəkən vidcet `tooltip_at(x, y)`-i yenidən təyin edərək yerə görə cavab verir və onların arasında klaviaturanın harada
olduğunu `tooltip_anchor()` ilə deyir:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## İpucunda düymələr

Adi sətir olduğu kimi, tildaları ilə birlikdə göstərilir, buna görə də yolu heç vaxt ekranlaşdırmaq lazım gəlmir.
Düyməni ipucunun `key` rəngi ilə seçdirmək üçün mətni `with_keys` ilə qurun, o, mətni `Markup` edir:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Xassələr

| İstənilən vidcetdə | Nədir |
|---|---|
| `tooltip` | Siçan onun üzərində dayandıqda göstərilən; heç nə üçün `""`. |
| `tooltip_passes` | Özününkü olmadıqda əcdadlarının cavab verməsinə icazə verib-vermədiyi. Siyahının sürüşdürmə zolağında `False`. |
| `tooltip_at(x, y)` | Öz koordinatlarındakı nöqtədə ipucu: yenidən təyin edilməyibsə `tooltip`. |
| `tooltip_anchor()` | Shift+F11 üçün klaviaturanın onda harada olduğu: karet, yoxdursa künc. |

| Tətbiqdə | Nədir |
|---|---|
| `tooltip_delay` | Qutu görünməzdən əvvəl göstəricinin dayandığı millisaniyələr. |
| `show_focus_tooltip()` | Klaviaturanın ipucunu indi göstərir; olmayan yerdə `False`. |

`Tooltip` vidcetinin özündə `text` (hər `\n` bir sətir) və göstəricinin xanası olan `anchor` var. O, özünü
lövbərdən bir xana aşağıda və sağda, kənardan çıxacağı halda isə ondan solda və ya yuxarıda yerləşdirir, ekrandan
enli sətirləri bölür. Onun `::key` hissəsi `Markup`-da adı çəkilən düymələri rəngləyir.

## Həmçinin baxın

- [`Tooltip` kitabxana arayışında](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), öz-özünə gedən qutu
- [Widget](widget.md), `tooltip`-in elan edildiyi yer
