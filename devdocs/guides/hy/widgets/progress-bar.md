<!-- source: 78e589ee2582 -->
# ProgressBar

Գոտի, որը լցվում է աշխատանքի կատարմանը զուգընթաց՝ `value`-ն `total`-ից, նկարված DOS Navigator-ի չափիչի նիշերով՝ `█` կատարված մասի և `▒` մնացածի համար։ Այն այնքան երկար է, որքան ասում է այն տեղադրողը․ կողքի տոկոսը կամ քանակը գրելը ձեր գործն է։

![Ֆայլեր պատճենող երկխոսության պատուհան՝ գոտին երկու հինգերորդով լցված, ներքևում՝ 40%](../../en/widgets/shots/progress-bar.svg)

## Նշագրման մեջ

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

Կապեք `value`-ն և `total`-ը այն բանին, ինչը հաշվում է աշխատանքը․ գոտին վերանկարվում է, երբ դրանցից որևէ մեկը փոխվում է։

## Python-ում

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

Հոսքում (thread) կատարվող աշխատանքը հաշվետվություն է գրում սովորական դաշտերում․ դրանք `value`-ի մեջ պատճենեք ցիկլի վրա (ժամանակաչափով կամ ուղարկված իրադարձությամբ), երբեք՝ հենց հոսքից։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `value` | `0` | Որքան է առաջ գնացել աշխատանքը։ |
| `total` | `0` | Մինչև որտեղ է այն գնում։ `0`-ը կամ պակասը աշխատանք է, որի մեջ ոչինչ չկա, և ցույց է տրվում որպես ավարտված։ |
| `fraction` | հաշվարկվող | Որքան է կատարված՝ 0-ից մինչև 1։ |
| `percent` | հաշվարկվող | Ամբողջ տոկոսներ՝ ներքև կլորացված․ 100՝ միայն ավարտվելիս։ |

| Ոճի հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `chars` | `dos` | Նիշերը՝ `dos` (`█▒`) կամ `ascii` (`#.`)։ |
| `::done` մաս | վիջեթի ոճը | Կատարված մասը, որպեսզի ոճերի աղյուսակը այն գունավորի մնացածից առանձին։ |

Նրա բարձրությունը լռելյայն մեկ շարք է։ Եթե սեփական `tooltip` չունի, մկնիկը նրա վրա պահելիս ցույց է տրվում, թե ճշգրիտ որքան է կատարված, որքանից, և ինչ է մնացել։

## Տե՛ս նաև

- [`ProgressBar` գրադարանի տեղեկատուում](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md)՝ այն աշխատանքի համար, որի ավարտը հնարավոր չէ ասել
- [Իրադարձությունների ցիկլը](../02-event-loop.md)՝ հոսքից հաշվետվություն տալու համար
