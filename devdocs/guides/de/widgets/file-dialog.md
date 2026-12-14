<!-- source: f2df04e013b9 -->
# FileDialog

Ein ganzer Dialog, um eine Datei zu benennen, eingetippt oder aus dem Verzeichnis gewählt, in dem sie liegt: `TFileDialog` von DOS Navigator. Er besteht aus einer Namenszeile mit Verlauf, einer [FileList](file-list.md) der Verzeichnisse und einer der Dateien, einem Infobereich sowie OK, Abbrechen und Hilfe. Führen Sie ihn aus, und er antwortet mit dem vollständigen Pfad oder `None`.

![Der Dateidialog listet das Verzeichnis eines Buchs, der Cursor auf "notes.md"](../../en/widgets/shots/file-dialog.svg)

## In Markup

`FileDialog` ist selbst eine Markup-Komponente, ein Dialog derselben Form ist also ein Dokument, das von ihm ableitet. Seine Kinder behalten ihre Ids: `target` (das Namens-[Field](field.md)), `dirs` und `files` (die Listen), `info` (der Bereich) sowie `pick`, `abandon` und `helper` (die Schaltflächen).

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

## In Python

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

Das Beispiel legt ein eigenes Verzeichnis an, damit das Bild überall gleich aussieht. Ein Programm nennt ein echtes:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` wird in einer Task erwartet, nie innerhalb eines Handlers: Ein Handler startet es mit `self.spawn(open_file(app))` ([Dialog](dialog.md) erklärt, warum).

Was OK bewirkt, hängt davon ab, was in der Namenszeile steht, gelesen relativ zum gelisteten Verzeichnis:

- ein Platzhalter (`*.txt`) listet das Verzeichnis durch ihn gefiltert, und der Dialog bleibt offen;
- ein Verzeichnis wird gelistet, und der Dialog bleibt offen;
- ein Name in einem existierenden Verzeichnis schließt den Dialog mit diesem Pfad;
- alles andere wird gemeldet, und die Zeile muss neu eingegeben werden.

Die Liste, die die Tastatur hat, schreibt ihren Eintrag in die Namenszeile und den Infobereich, während sich der Cursor bewegt. Der vollständige Pfad wird im Verlauf `history_id` gespeichert, sodass das `▐↓▌` der Zeile die zuvor geöffneten Dateien aufklappt.

## Konstruktor

| Schlüsselwort | Standard | Bedeutung |
|---|---|---|
| `title` | `"Open file"` | Der Titel des Rahmens. |
| `label` | `"~N~ame"` | Wie die Namenszeile beschriftet ist. |
| `history_id` | `""` | Der Verlauf, in dem der vollständige Pfad gespeichert wird; das `▐↓▌` der Zeile klappt ihn auf. |
| `directory` | das aktuelle | Das zuerst gelistete Verzeichnis. |
| `wildcard` | `"*"` | Welche Dateien gelistet werden. |
| `hidden` | `False` | Ob Namen gelistet werden, die mit einem Punkt beginnen. |
| `ok_text` | `"O~K~"` | Die Beschriftung der OK-Schaltfläche (*Öffnen*, *Speichern*). |
| `unlisted` | `None` | Ein Ort, den dieser Dialog nicht listen kann (das Laufwerk eines anderen Programms): Die Listen bleiben leer, und die Zeile wird so beantwortet, wie sie eingetippt wurde. |

Nach der Konstruktion sind `directory` und `wildcard` das, was gelistet wird, und `file_name()` ist die Zeile als vollständiger Pfad.

## Tasten

| Taste | Wirkung |
|---|---|
| Enter oder ein Doppelklick in einer Liste | OK |
| Tab, Shift+Tab | Das nächste oder vorige Steuerelement; eine leere Liste *Dateien* wird übersprungen |
| Left, Right | Das vorige oder nächste Steuerelement, außer solange die Namenszeile die Tastatur hat |
| Down in der Namenszeile | Ihren Verlauf aufklappen |
| Tippen in einer Liste | Darin suchen ([FileList](file-list.md)) |
| F1, Hilfe | Der Befehl `Help`, den die Anwendung behandelt |

## Siehe auch

- [`FileDialog` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
