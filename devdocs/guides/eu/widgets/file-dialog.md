<!-- source: f2df04e013b9 -->
# FileDialog

Fitxategi bat izendatzeko elkarrizketa-koadro oso bat, izena idatzita edo dagoen karpetatik hautatuta: DOS
Navigator-en `TFileDialog`. Historia duen izen-lerro bat da, karpeten [FileList](file-list.md) bat eta fitxategiena
beste bat, informazio-panel bat, eta OK, Cancel eta Help botoiak. Exekutatu, eta bide-izen osoa erantzuten du, edo
`None`.

![Fitxategi-elkarrizketa liburu baten karpeta zerrendatzen, kurtsorea "notes.md" fitxategian duela](../../en/widgets/shots/file-dialog.svg)

## Markaketan

`FileDialog` bera markaketa-osagai bat da; beraz, forma bereko elkarrizketa-koadro bat hartatik eratortzen den
dokumentu bat da. Haurrek beren id-ak mantentzen dituzte: `target` (izenaren [Field](field.md) eremua), `dirs` eta
`files` (zerrendak), `info` (panela), eta `pick`, `abandon` eta `helper` (botoiak).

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

## Pythonen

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

Adibideak bere karpeta propioa sortzen du, irudia leku guztietan berdina izan dadin. Programa batek benetako bat
izendatzen du:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` ataza batetik itxaroten da (await), inoiz ez kudeatzaile baten barruan: kudeatzaile batek
`self.spawn(open_file(app))` deiarekin abiarazten du ([Dialog](dialog.md) orriak azaltzen du zergatik).

OK botoiak zer egiten duen izen-lerroak dioenaren araberakoa da, zerrendatutako karpetarekiko irakurrita:

- komodin batek (`*.txt`) karpeta haren bidez zerrendatzen du, eta elkarrizketa-koadroa irekita geratzen da;
- karpeta bat zerrendatu egiten da, eta elkarrizketa-koadroa irekita geratzen da;
- existitzen den karpeta bateko izen batek elkarrizketa-koadroa ixten du bide-izen horrekin;
- beste edozer jakinarazi egiten da, eta lerroa berriro idatzi behar da.

Teklatua duen zerrendak bere sarrera izen-lerroan eta informazio-panelean jartzen du kurtsorea mugitu ahala. Bide-izen
osoa `history_id` historian gordetzen da, eta, beraz, lerroaren `▐↓▌` botoiak lehenago irekitako fitxategiak
zabaltzen ditu.

## Eraikitzailea

| Gako-hitzezko argumentua | Lehenetsia | Zer den |
|---|---|---|
| `title` | `"Open file"` | Markoaren izenburua. |
| `label` | `"~N~ame"` | Izen-lerroaren izena. |
| `history_id` | `""` | Bide-izen osoa gordetzen den historia; lerroaren `▐↓▌` botoiak zabaltzen du. |
| `directory` | unekoa | Lehenik zerrendatzen den karpeta. |
| `wildcard` | `"*"` | Zein fitxategi zerrendatzen diren. |
| `hidden` | `False` | Puntuz hasten diren izenak zerrendatzen diren. |
| `ok_text` | `"O~K~"` | OK botoiaren etiketa (*Ireki*, *Gorde*). |
| `unlisted` | `None` | Elkarrizketa-koadro honek zerrendatu ezin duen leku bat (beste programa baten unitatea): zerrendak hutsik geratzen dira, eta lerroa idatzi bezala erantzuten da. |

Eraiki ondoren, `directory` eta `wildcard` dira zerrendatzen dena, eta `file_name()` lerroa bide-izen oso gisa.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Enter, edo klik bikoitza zerrenda batean | OK |
| Tab, Shift+Tab | Hurrengo edo aurreko kontrola; *Fitxategiak* zerrenda hutsik badago, saltatu egiten da |
| Left, Right | Aurreko edo hurrengo kontrola, izen-lerroak teklatua duen bitartean izan ezik |
| Down izen-lerroan | Bere historia zabaldu |
| Zerrenda batean idaztea | Bertan bilatu ([FileList](file-list.md)) |
| F1, Help | `Help` komandoa, aplikazioak kudea dezan |

## Ikusi hauek ere

- [`FileDialog` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
