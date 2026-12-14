<!-- source: 3ba862d1356b -->
# HexLine

Басқа жол мәтінінің байттары hex жұптары ретінде, hex түрінде өңделеді: DOS Navigator-дың `THexLine`-ы, қарау
құралының *Табу* терезесі оны *Ізделетін* өрісінің астына қояды. Ол `link` атаған [InputLine](input-line.md)
мәтінін көрсетеді және өңдейді; кез келгенінде теру екеуін де өзгертеді.

![Мәтін жолы және оның астында сол мәтін hex байттары түрінде көрсетілген диалог терезесі](../../en/widgets/shots/hex-line.svg)

## Белгілеуде

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Python-да

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` байттарды сақтайды. Олар -- `encoding` кодтауындағы мәтін, бірақ hex өңдеуі сол кодтауда мәтін болмайтын
байттар жасай алады (UTF-8-дегі `FF`): `data` оларды сақтайды, ал мәтін жолы декодталмайтын жерге `U+FFFD`
көрсетеді. Сізге байттар керек болса, мәтінді емес, `data`-ны оқыңыз.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `link` | `None` | Мәтінін осы жол көрсететін `InputLine`; белгілеуде -- сол құжаттағы `id`. |
| `encoding` | `"utf-8"` | Мәтін байттарда қандай кодтауда. |
| `data` | `b""` | Байттар, әр өңдеуде толығымен ауыстырылады. |
| `cursor` | `0` | Меңзер тұрған байт. |
| `low` | `False` | Меңзер байттың кіші жартысында (low nibble) тұр ма. |

## Пернелер

| Перне | Не істейді |
|---|---|
| `0`-`9`, `A`-`F` | Алдымен үлкен жартысын, сосын кішісін орнатып, келесіге өтеді; соңынан асқанда алдымен `00` байты қосылады |
| Left, Right | Жарты байтқа жылжиды |
| Backspace | Алдыңғы байтты өшіреді (кіші жартысында тұрса -- меңзердің астындағысын) |
| Delete | Меңзердің астындағы байтты өшіреді |
| Up | Shift+Tab сияқты, алдыңғы басқару элементіне өтеді |

Басқа кез келген басылатын перне жұтылады. Tab, Enter және Esc -- диалог терезесінікі. Екі меңзер бір-біріне ереді,
ал жол айнадай шағылысқан экранда да солдан оңға қалады.

## Сондай-ақ қараңыз

- [`HexLine` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
