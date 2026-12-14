<!-- source: f2df04e013b9 -->
# FileDialog

Isang buong dialog box para sa pagpapangalan ng file, tina-type o pinipili mula sa directory na kinaroroonan nito:
ang `TFileDialog` ng DOS Navigator. Binubuo ito ng isang linya ng pangalan na may history, isang
[FileList](file-list.md) ng mga directory at isa ng mga file, isang info pane, at OK, Cancel at Help. Patakbuhin ito
at isasagot nito ang buong path, o `None`.

![Ang file dialog na naglilista ng directory ng isang aklat, nasa "notes.md" ang cursor](../../en/widgets/shots/file-dialog.svg)

## Sa markup

Markup component mismo ang `FileDialog`, kaya ang dialog box na kapareho ang hugis ay isang dokumentong nagmumula
rito. Pinananatili ng mga child nito ang kanilang mga id: `target` (ang [Field](field.md) ng pangalan), `dirs` at
`files` (ang mga listahan), `info` (ang pane), at `pick`, `abandon` at `helper` (ang mga button).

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

## Sa Python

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

Gumagawa ang halimbawa ng sarili nitong directory para pare-pareho ang larawan saanman. Ang isang program ay
nagpapangalan ng totoong directory:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

Ina-await ang `execute` mula sa isang task, hindi kailanman sa loob ng handler: sinisimulan ito ng handler gamit ang
`self.spawn(open_file(app))` (ipinapaliwanag ng [Dialog](dialog.md) kung bakit).

Ang ginagawa ng OK ay nakadepende sa sinasabi ng linya ng pangalan, na binabasa kaugnay ng directory na nakalista:

- inililista ng wildcard (`*.txt`) ang directory sa pamamagitan nito, at nananatiling bukas ang dialog box;
- inililista ang isang directory, at nananatiling bukas ang dialog box;
- isinasara ng pangalan sa isang directory na umiiral ang dialog box nang may path na iyon;
- iniuulat ang anumang iba pa, at kailangang i-type muli ang linya.

Alinmang listahan ang may hawak ng keyboard ay naglalagay ng entry nito sa linya ng pangalan at sa info pane habang
gumagalaw ang cursor. Itinatala ang buong path sa history na `history_id`, kaya ibinababa ng `▐↓▌` ng linya ang mga
file na binuksan dati.

## Constructor

| Keyword | Default | Ano ito |
|---|---|---|
| `title` | `"Open file"` | Ang pamagat ng frame. |
| `label` | `"~N~ame"` | Ang tawag sa linya ng pangalan. |
| `history_id` | `""` | Ang history kung saan itinatala ang buong path; ibinababa ito ng `▐↓▌` ng linya. |
| `directory` | ang kasalukuyan | Ang directory na unang inililista. |
| `wildcard` | `"*"` | Kung aling mga file ang inililista. |
| `hidden` | `False` | Kung inililista ang mga pangalang nagsisimula sa tuldok. |
| `ok_text` | `"O~K~"` | Ang caption ng button na OK (*Buksan*, *I-save*). |
| `unlisted` | `None` | Isang lugar na hindi mailista ng dialog box na ito (drive ng ibang program): nananatiling walang laman ang mga listahan, at sinasagot ang linya ayon sa pagkaka-type. |

Pagkatapos ng construction, ang `directory` at `wildcard` ang nakalista at ang `file_name()` ay ang linya bilang
buong path.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Enter, o i-double-click sa isang listahan | OK |
| Tab, Shift+Tab | Ang susunod o naunang control; nilalaktawan ang walang lamang listahang *Mga file* |
| Left, Right | Ang naunang o susunod na control, maliban habang nasa linya ng pangalan ang keyboard |
| Down sa linya ng pangalan | Ibaba ang history nito |
| Pag-type sa isang listahan | Hanapin dito ([FileList](file-list.md)) |
| F1, Help | Ang utos na `Help`, para hawakan ng application |

## Tingnan din

- [`FileDialog` sa sanggunian ng library](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
