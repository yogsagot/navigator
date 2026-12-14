<!-- source: f2df04e013b9 -->
# FileDialog

Un quadre de diàleg sencer per donar nom a un fitxer, escrit o triat del directori on és: el `TFileDialog` de DOS
Navigator. Té una línia de nom amb historial, una [FileList](file-list.md) de directoris i una de fitxers, una
subfinestra d'informació, i OK, Cancel·la i Ajuda. Executeu-lo i respon el camí complet, o `None`.

![El quadre de diàleg de fitxers que mostra el directori d'un llibre, amb el cursor a «notes.md»](../../en/widgets/shots/file-dialog.svg)

## En marcatge

`FileDialog` és ell mateix un component de marcatge, de manera que un quadre de diàleg de la mateixa forma és un
document que en deriva. Els seus fills conserven els seus identificadors: `target` (el [Field](field.md) del nom),
`dirs` i `files` (les llistes), `info` (la subfinestra) i `pick`, `abandon` i `helper` (els botons).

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

L'exemple crea un directori propi perquè la imatge sigui la mateixa a tot arreu. Un programa n'indica un de real:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` s'espera (await) des d'una tasca, mai dins d'un gestor: un gestor l'engega amb `self.spawn(open_file(app))`
([Dialog](dialog.md) explica per què).

El que fa OK depèn del que diu la línia del nom, llegit en relació amb el directori que es mostra:

- un comodí (`*.txt`) mostra el directori a través d'ell, i el quadre de diàleg es queda obert;
- un directori es mostra, i el quadre de diàleg es queda obert;
- un nom en un directori que existeix tanca el quadre de diàleg amb aquest camí;
- qualsevol altra cosa s'informa, i la línia s'ha de tornar a escriure.

La llista que té el teclat posa la seva entrada a la línia del nom i a la subfinestra d'informació a mesura que el
cursor es mou. El camí complet es desa a l'historial `history_id`, de manera que el `▐↓▌` de la línia desplega els
fitxers oberts abans.

## Constructor

| Paraula clau | Per defecte | Què és |
|---|---|---|
| `title` | `"Open file"` | El títol del marc. |
| `label` | `"~N~ame"` | Com s'anomena la línia del nom. |
| `history_id` | `""` | L'historial on es desa el camí complet; el `▐↓▌` de la línia el desplega. |
| `directory` | l'actual | El directori que es mostra primer. |
| `wildcard` | `"*"` | Quins fitxers es mostren. |
| `hidden` | `False` | Si es mostren els noms que comencen amb un punt. |
| `ok_text` | `"O~K~"` | El rètol del botó OK (*Obre*, *Desa*). |
| `unlisted` | `None` | Un lloc que aquest quadre de diàleg no pot llistar (la unitat d'un altre programa): les llistes queden buides, i la línia es respon tal com s'ha escrit. |

Després de la construcció, `directory` i `wildcard` són el que es mostra i `file_name()` és la línia com a camí
complet.

## Tecles

| Tecla | Què fa |
|---|---|
| Enter, o un doble clic en una llista | OK |
| Tab, Shift+Tab | El control següent o l'anterior; una llista *Fitxers* buida se salta |
| Left, Right | El control anterior o el següent, excepte mentre la línia del nom té el teclat |
| Down a la línia del nom | Desplega el seu historial |
| Escriure en una llista | La cerca ([FileList](file-list.md)) |
| F1, Ajuda | L'ordre `Help`, perquè la gestioni l'aplicació |

## Vegeu també

- [`FileDialog` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
