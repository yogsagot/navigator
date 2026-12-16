<!-- source: f2df04e013b9 -->
# FileDialog

Unha caixa de diálogo enteira para nomear un ficheiro, escrito ou escollido no directorio no que está: o
`TFileDialog` de DOS Navigator. Consta dunha liña para o nome cun historial, unha [FileList](file-list.md) de
directorios e outra de ficheiros, un panel de información e os botóns OK, Cancelar e Axuda. Execútea e responde coa
ruta completa, ou con `None`.

![A caixa de diálogo de ficheiros listando o directorio dun libro, co cursor en «notes.md»](../../en/widgets/shots/file-dialog.svg)

## En marcado

`FileDialog` é en si mesmo un compoñente de marcado, así que unha caixa de diálogo coa mesma forma é un documento
que deriva del. Os seus fillos conservan os seus ids: `target` (o [Field](field.md) do nome), `dirs` e `files` (as
listas), `info` (o panel) e `pick`, `abandon` e `helper` (os botóns).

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

## En Python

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

O exemplo crea un directorio propio para que a imaxe sexa a mesma en todas partes. Un programa nomea un real:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` agárdase desde unha tarefa, nunca dentro dun manexador: un manexador iníciao con
`self.spawn(open_file(app))` ([Dialog](dialog.md) explica por que).

O que fai OK depende do que diga a liña do nome, lido en relación co directorio listado:

- un comodín (`*.txt`) lista o directorio a través del, e a caixa de diálogo segue aberta;
- un directorio lístase, e a caixa de diálogo segue aberta;
- un nome nun directorio que existe pecha a caixa de diálogo con esa ruta;
- calquera outra cousa infórmase como erro, e hai que volver escribir a liña.

A lista que teña o teclado pon a súa entrada na liña do nome e no panel de información a medida que se move o cursor.
A ruta completa rexístrase no historial `history_id`, polo que o `▐↓▌` da liña desprega os ficheiros abertos antes.

## Construtor

| Argumento por palabra clave | Por defecto | Que é |
|---|---|---|
| `title` | `"Open file"` | O título do marco. |
| `label` | `"~N~ame"` | Como se chama a liña do nome. |
| `history_id` | `""` | O historial no que se rexistra a ruta completa; o `▐↓▌` da liña despregao. |
| `directory` | o actual | O directorio que se lista primeiro. |
| `wildcard` | `"*"` | Que ficheiros se listan. |
| `hidden` | `False` | Se se listan os nomes que comezan por un punto. |
| `ok_text` | `"O~K~"` | O rótulo do botón OK (*Abrir*, *Gardar*). |
| `unlisted` | `None` | Un lugar que esta caixa de diálogo non pode listar (a unidade doutro programa): as listas quedan baleiras e a liña respóndese tal como se escribiu. |

Despois da construción, `directory` e `wildcard` son o que se lista, e `file_name()` é a liña como ruta completa.

## Teclas

| Tecla | Que fai |
|---|---|
| Enter, ou un dobre clic nunha lista | OK |
| Tab, Shift+Tab | O control seguinte ou o anterior; unha lista *Ficheiros* baleira sáltase |
| Left, Right | O control anterior ou o seguinte, salvo mentres a liña do nome ten o teclado |
| Down na liña do nome | Despregar o seu historial |
| Escribir nunha lista | Buscar nela ([FileList](file-list.md)) |
| F1, Axuda | A orde `Help`, para que a xestione a aplicación |

## Vexa tamén

- [`FileDialog` na referencia da biblioteca](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
