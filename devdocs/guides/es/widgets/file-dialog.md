<!-- source: f2df04e013b9 -->
# FileDialog

Un cuadro de diálogo completo para nombrar un archivo, escrito o elegido en el directorio donde está: el
`TFileDialog` de DOS Navigator. Consta de una línea para el nombre con historial, un [FileList](file-list.md) de
directorios y otro de archivos, un panel de información, y Aceptar, Cancelar y Ayuda. Al ejecutarlo responde con la
ruta completa, o `None`.

![El cuadro de diálogo de archivos listando el directorio de un libro, con el cursor en "notes.md"](../../en/widgets/shots/file-dialog.svg)

## En el marcado

`FileDialog` es en sí un componente de marcado, así que un cuadro de diálogo de la misma forma es un documento que
deriva de él. Sus hijos conservan sus ids: `target` (el [Field](field.md) del nombre), `dirs` y `files` (las
listas), `info` (el panel) y `pick`, `abandon` y `helper` (los botones).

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

El ejemplo crea un directorio propio para que la imagen sea la misma en todas partes. Un programa nombra uno real:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` se espera desde una tarea, nunca dentro de un manejador: un manejador la inicia con
`self.spawn(open_file(app))` ([Dialog](dialog.md) explica por qué).

Lo que hace Aceptar depende de lo que diga la línea del nombre, leída en relación con el directorio listado:

- un comodín (`*.txt`) lista el directorio a través de él, y el cuadro de diálogo sigue abierto;
- un directorio se lista, y el cuadro de diálogo sigue abierto;
- un nombre en un directorio que existe cierra el cuadro de diálogo con esa ruta;
- cualquier otra cosa se notifica, y hay que volver a escribir la línea.

La lista que tenga el teclado pone su entrada en la línea del nombre y en el panel de información a medida que se
mueve el cursor. La ruta completa se guarda en el historial `history_id`, así que el `▐↓▌` de la línea despliega los
archivos abiertos antes.

## Constructor

| Palabra clave | Predeterminado | Qué es |
|---|---|---|
| `title` | `"Open file"` | El título del marco. |
| `label` | `"~N~ame"` | Cómo se llama la línea del nombre. |
| `history_id` | `""` | El historial en el que se guarda la ruta completa; el `▐↓▌` de la línea lo despliega. |
| `directory` | el actual | El directorio que se lista primero. |
| `wildcard` | `"*"` | Qué archivos se listan. |
| `hidden` | `False` | Si se listan los nombres que empiezan por punto. |
| `ok_text` | `"O~K~"` | El rótulo del botón Aceptar (*Abrir*, *Guardar*). |
| `unlisted` | `None` | Un lugar que este cuadro de diálogo no puede listar (la unidad de otro programa): las listas quedan vacías y la línea se responde tal como se escribió. |

Tras la construcción, `directory` y `wildcard` son lo que se lista y `file_name()` es la línea como ruta completa.

## Teclas

| Tecla | Qué hace |
|---|---|
| Enter, o un doble clic en una lista | Aceptar |
| Tab, Shift+Tab | El control siguiente o anterior; una lista *Archivos* vacía se salta |
| Left, Right | El control anterior o siguiente, salvo mientras la línea del nombre tiene el teclado |
| Down en la línea del nombre | Despliega su historial |
| Escribir en una lista | La busca ([FileList](file-list.md)) |
| F1, Ayuda | El comando `Help`, para que lo atienda la aplicación |

## Véase también

- [`FileDialog` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
