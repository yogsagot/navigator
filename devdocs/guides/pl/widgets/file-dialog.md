<!-- source: f2df04e013b9 -->
# FileDialog

Całe okno dialogowe do wskazania pliku, wpisanego lub wybranego z katalogu, w którym leży: `TFileDialog` z DOS
Navigatora. Składa się z wiersza nazwy z historią, listy [FileList](file-list.md) katalogów i drugiej z plikami,
panelu informacji oraz przycisków OK, Anuluj i Pomoc. Po uruchomieniu odpowiada pełną ścieżką albo `None`.

![Okno dialogowe plików z katalogiem książki, kursor na „notes.md”](../../en/widgets/shots/file-dialog.svg)

## W znacznikach

`FileDialog` sam jest komponentem w znacznikach, więc okno dialogowe tego samego kształtu to dokument, który z niego
dziedziczy. Jego dzieci zachowują swoje identyfikatory: `target` ([Field](field.md) nazwy), `dirs` i `files` (listy),
`info` (panel) oraz `pick`, `abandon` i `helper` (przyciski).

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

## W Pythonie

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

Przykład tworzy własny katalog, żeby obrazek wszędzie wyglądał tak samo. Program podaje prawdziwy:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

Na `execute` czeka się z zadania, nigdy wewnątrz procedury obsługi: procedura obsługi uruchamia je przez
`self.spawn(open_file(app))` ([Dialog](dialog.md) wyjaśnia dlaczego).

To, co robi OK, zależy od zawartości wiersza nazwy, odczytanej względem wyświetlanego katalogu:

- maska (`*.txt`) wyświetla katalog przez nią, a okno dialogowe zostaje otwarte;
- katalog zostaje wyświetlony, a okno dialogowe zostaje otwarte;
- nazwa w istniejącym katalogu zamyka okno dialogowe z tą ścieżką;
- wszystko inne jest zgłaszane i wiersz trzeba wpisać ponownie.

Lista, która ma klawiaturę, wstawia swoją pozycję do wiersza nazwy i panelu informacji w miarę ruchu kursora. Pełna
ścieżka jest zapisywana w historii `history_id`, więc `▐↓▌` wiersza rozwija pliki otwarte wcześniej.

## Konstruktor

| Argument nazwany | Domyślnie | Co to jest |
|---|---|---|
| `title` | `"Open file"` | Tytuł ramki. |
| `label` | `"~N~ame"` | Jak nazywa się wiersz nazwy. |
| `history_id` | `""` | Historia, w której zapisywana jest pełna ścieżka; `▐↓▌` wiersza ją rozwija. |
| `directory` | bieżący | Katalog wyświetlany na początku. |
| `wildcard` | `"*"` | Które pliki są wyświetlane. |
| `hidden` | `False` | Czy wyświetlane są nazwy zaczynające się od kropki. |
| `ok_text` | `"O~K~"` | Podpis przycisku OK (*Otwórz*, *Zapisz*). |
| `unlisted` | `None` | Miejsce, którego to okno dialogowe nie potrafi wyświetlić (napęd innego programu): listy zostają puste, a wiersz jest przyjmowany tak, jak go wpisano. |

Po utworzeniu `directory` i `wildcard` mówią, co jest wyświetlane, a `file_name()` to wiersz jako pełna ścieżka.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Enter albo dwuklik na liście | OK |
| Tab, Shift+Tab | Następna lub poprzednia kontrolka; pusta lista *Pliki* jest pomijana |
| Left, Right | Poprzednia lub następna kontrolka, chyba że klawiaturę ma wiersz nazwy |
| Down w wierszu nazwy | Rozwija jego historię |
| Pisanie na liście | Wyszukuje na niej ([FileList](file-list.md)) |
| F1, Pomoc | Polecenie `Help`, które obsługuje aplikacja |

## Zobacz też

- [`FileDialog` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
