<!-- source: f2df04e013b9 -->
# FileDialog

Uma caixa de diálogo inteira para dar nome a um arquivo, digitado ou escolhido no diretório em que está: o
`TFileDialog` do DOS Navigator. Ela é uma linha de nome com histórico, um [FileList](file-list.md) de diretórios e
outro de arquivos, um painel de informações e OK, Cancelar e Ajuda. Execute-a e ela responde com o caminho completo,
ou `None`.

![A caixa de diálogo de arquivo listando o diretório de um livro, o cursor em "notes.md"](../../en/widgets/shots/file-dialog.svg)

## Na marcação

`FileDialog` é ele próprio um componente em marcação, então uma caixa de diálogo com a mesma forma é um documento
derivado dele. Os seus filhos mantêm os seus ids: `target` (o [Field](field.md) do nome), `dirs` e `files` (as
listas), `info` (o painel) e `pick`, `abandon` e `helper` (os botões).

```nml
from navml.widgets.dialog.file_dialog import FileDialog

#: Save a palette: the same dialog, its button called Save.
SavePaletteDialog(FileDialog):
    title: "Save palette"
```

```python
from navml.widgets.dialog.file_dialog import FileDialog


class SavePaletteDialog(FileDialog):  # the hand-written half
    def __init__(self, **kwargs) -> None:
        super().__init__(label="~F~ile name", wildcard="*.nss", ok_text="~S~ave", **kwargs)
```

## Em Python

<!-- shot: 64x21 -->
```python
import os
import tempfile
import time
from pathlib import Path

from navml.widgets.dialog.file_dialog import FileDialog

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> FileDialog:
    with tempfile.TemporaryDirectory() as scratch:
        book = Path(scratch)
        for name in ("drafts", "images"):
            (book / name).mkdir()
        for name, size in (("chapter-1.md", 18_204), ("chapter-2.md", 21_977),
                           ("notes.md", 3_412), ("outline.txt", 960)):
            (book / name).write_bytes(b"x" * size)
            os.utime(book / name, (WHEN, WHEN))
        for name in ("drafts", "images"):
            os.utime(book / name, (WHEN, WHEN))
        # The dialog reads the directory here, in its constructor.
        return FileDialog(title="Open file", label="~F~ile name", history_id="open_file", directory=book)
```

O exemplo cria um diretório próprio para que a imagem seja a mesma em todo lugar. Um programa indica um real:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` é aguardado a partir de uma tarefa, nunca dentro de um tratador: um tratador o inicia com
`self.spawn(open_file(app))` ([Dialog](dialog.md) explica por quê).

O que OK faz depende do que a linha de nome diz, lida em relação ao diretório listado:

- um curinga (`*.txt`) lista o diretório através dele, e a caixa de diálogo continua aberta;
- um diretório é listado, e a caixa de diálogo continua aberta;
- um nome em um diretório que existe fecha a caixa de diálogo com esse caminho;
- qualquer outra coisa é informada, e a linha deve ser digitada de novo.

A lista que estiver com o teclado coloca a sua entrada na linha de nome e no painel de informações conforme o cursor
se move. O caminho completo é registrado no histórico `history_id`, então o `▐↓▌` da linha abre os arquivos abertos
antes.

## Construtor

| Argumento nomeado | Padrão | O que é |
|---|---|---|
| `title` | `"Open file"` | O título da moldura. |
| `label` | `"~N~ame"` | Como a linha de nome é chamada. |
| `history_id` | `""` | O histórico em que o caminho completo é registrado; o `▐↓▌` da linha o abre. |
| `directory` | o atual | O diretório listado primeiro. |
| `wildcard` | `"*"` | Quais arquivos são listados. |
| `hidden` | `False` | Se nomes que começam com um ponto são listados. |
| `ok_text` | `"O~K~"` | A legenda do botão OK (*Abrir*, *Salvar*). |
| `unlisted` | `None` | Um lugar que esta caixa de diálogo não consegue listar (a unidade de outro programa): as listas ficam vazias, e a linha é respondida como foi digitada. |

Depois da construção, `directory` e `wildcard` são o que está listado e `file_name()` é a linha como caminho completo.

## Teclas

| Tecla | O que faz |
|---|---|
| Enter, ou um clique duplo em uma lista | OK |
| Tab, Shift+Tab | O controle seguinte ou anterior; uma lista *Arquivos* vazia é pulada |
| Left, Right | O controle anterior ou seguinte, exceto enquanto a linha de nome estiver com o teclado |
| Down na linha de nome | Abre o seu histórico |
| Digitar em uma lista | Busca nela ([FileList](file-list.md)) |
| F1, Ajuda | O comando `Help`, para a aplicação tratar |

## Veja também

- [`FileDialog` na referência da biblioteca](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
