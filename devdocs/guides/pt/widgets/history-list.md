<!-- source: 712ab3f62a2c -->
# HistoryList

A lista das linhas digitadas antes, aberta sobre uma linha de entrada pelo botão `▐↓▌` ao lado dela: o `THistory` e o
`THistoryWindow` do Turbo Vision. Você posiciona o botão, um `History`; a lista, uma `HistoryList`, é o que ele abre.
Todos os botões que nomeiam o mesmo `history_id` compartilham uma lista, guardada no banco de dados entre as sessões.

![Uma caixa de diálogo "Find" com seu histórico aberto sobre a linha, o cursor na segunda entrada](../../en/widgets/shots/history-list.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

O botão vem logo depois de sua linha e nomeia a linha por `link`. Um [Field](field.md) é um título, uma linha e este
botão num só: `history_id: "find"` num campo é tudo o que é preciso.

## Em Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` é o armazenamento que todo botão usa: `add(id, text)` põe uma linha no topo (uma lista guarda vinte, as mais
novas primeiro), `entries(id)` lê uma de volta, `remove` e `clear` esquecem. A lista da imagem foi aberta por
`History.open()`, como Down na linha faz. Primeiro ele registrou o próprio texto da linha, `on_key`, então a lista abre
na segunda entrada, a anterior.

Não é preciso fazer mais nada para lembrar o que é digitado: aceitar o diálogo registra cada linha que tem histórico, e
cancelá-lo não registra nada. Chame `button.record()` para fazer isso você mesmo.

### Uma lista fixa no lugar

Um botão que recebe `choices` abre essas escolhas no lugar de um histórico: uma lista que o programa entrega, como os
usuários que podem receber a posse de um arquivo. Ele não registra nada, abre na entrada que a linha já contém, e digitar faz
uma busca nela.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Propriedades

`History`, o botão:

| Propriedade | Padrão | O que é |
|---|---|---|
| `link` | `None` | A [InputLine](input-line.md) cujo texto ele lembra e substitui. |
| `history_id` | `""` | Qual lista; todos os botões que nomeiam o mesmo id a compartilham. |
| `choices` | `[]` | Uma lista fixa para abrir no lugar do histórico, quando não está vazia. |

`store` é o `HistoryStore` que ele lê, `HISTORY` a menos que um programa entregue outro. A `HistoryList` que ele abre
é um [ListViewer](list-viewer.md) uma coluna mais largo que a linha de cada lado e com oito linhas de altura, recortado
ao diálogo.

## Eventos e teclas

| Tecla | O que faz |
|---|---|
| Down na linha, ou um clique em `▐↓▌` | Registra a linha e abre a lista |
| Enter, um clique duplo | Põe a entrada na linha, selecionada inteira, para que digitar a substitua |
| Esc | Fecha a lista; a linha fica como estava |
| Del | Esquece a entrada sob o cursor (só num histórico) |
| Digitação | Busca numa lista `choices`: a primeira entrada que começa assim |

## Veja também

- [`History` e `HistoryList` na referência da biblioteca](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [O banco de dados](../12-database.md)
