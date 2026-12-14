<!-- source: ff1567019586 -->
# ChoiceLine

Uma linha em que se escolhe, nunca se digita: seu texto só pode vir de uma lista fixa, que o botão `▐↓▌` ao lado
abre. Ela tem a aparência de uma [InputLine](input-line.md) e recebe o foco como ela, de modo que um erro de digitação
não pode acontecer. A maioria dos diálogos a usa por meio de [ChoiceField](choice-field.md), que acrescenta o rótulo
e o botão.

![Uma linha de escolha com "root", com seu botão de abrir a lista](../../en/widgets/shots/choice-line.svg)

## Na marcação

A lista pertence ao botão, um `History` com `choices` e vinculado à linha:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Em Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` abre a lista pelo código; `owner.value` é a escolha.

## Propriedades

`ChoiceLine` não acrescenta nenhuma propriedade às de [InputLine](input-line.md): `value` é o texto, uma das
`choices` do botão ou aquilo com que foi inicializada. A lista são as `choices` do `History` vinculado.

## Teclas

| Tecla | O que faz |
|---|---|
| Qualquer tecla exceto as abaixo, inclusive Enter | Abre a lista; uma tecla imprimível também inicia a busca nela, então `ro` vai parar em `root` |
| Tab, Shift+Tab, Esc, Alt+letra | Deixadas para o diálogo |
| Up, Down | Deixadas para o diálogo |

Um clique também abre a lista; uma colagem é recusada. Na lista aberta, Enter ou um clique duplo escolhe a entrada, e
Esc deixa a linha como estava.

## Veja também

- [`ChoiceLine` na referência da biblioteca](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
