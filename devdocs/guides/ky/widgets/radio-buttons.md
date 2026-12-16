<!-- source: 6d035ea79436 -->
# RadioButtons

Так бирөө тандалган тандоолордун мамычасы: Turbo Vision'дун `TRadioButtons`. Анын `value` мааниси — тандалганынын
индекси. [CheckBoxes](check-boxes.md) сыяктуу эле, бул да [Cluster](cluster.md).

![Диалогдогу үч өчүргүч, экинчиси тандалган](../../en/widgets/shots/radio-buttons.svg)

## Белгилөөдө

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python'до

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Жоопту индекс же анын аталышы катары окуңуз:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `items` | `[]` | Аталыштар, ар биринде милдеттүү эмес `~A~` тамгасы. |
| `value` | `0` | Тандалган элементтин индекси. |
| `sel` | `0` | Клавиатура турган элемент; бул жерде аны жылдыруу элементти да тандайт. |
| `enable_mask` | `-1` | Тандала ала турган элементтер, ар бирине бир бит; тазаланган бит элементти боз кылат. |
| `tooltips` | `[]` | Ар бир элементтин кеңеши, `items` менен шайкеш. |
| `choice` | | Тандалган аталыш, `~` белгисиз (окуу үчүн гана). |

`height` батыргандан көп катарлар кийинки мамычада уланат.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Up, Down, Home, End | Жылуу жана жылган элементти тандоо |
| Left, Right | Кийинки мамыча, бир нечеси болгондо |
| Space | Элементти тандоо |
| Alt+тамга, тамга | Аталышында ошол тамга белгиленген элементти тандоо |

Чыкылдатуу көрсөткүч астындагы элементти тандайт.

## Ошондой эле караңыз

- [`RadioButtons` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
