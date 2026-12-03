# Menu użytkownika i powiązania plików

## Menu użytkownika

`F2` otwiera menu z własnymi poleceniami. Navigator szuka pliku o nazwie `.navigator-menu.ini` w katalogu panelu i
w każdym katalogu nad nim; to jest menu *lokalne*. Gdy go nie ma, używa menu *globalnego*, czyli `menu.ini` w
katalogu konfiguracji Navigatora.

![Menu użytkownika dostarczane z Navigatorem: cztery polecenia i pięć podmenu](shots/user-menu.svg)

W menu `F2` przełącza między menu lokalnym a globalnym, a `F4` otwiera pokazane menu w edytorze. Edytują je także
*Opcje > Menu globalne* i *Menu lokalne*.

### Pisanie menu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` to pozycja. Wcięte wiersze pod nią to kolejne polecenia tej samej pozycji.
- `[Name]` rozpoczyna podmenu, a `[Name/Inner]` podmenu wewnątrz niego.
- Wiersz zawierający tylko `-` to separator.
- `~` przed literą czyni ją klawiszem skrótu pozycji. Pozycję, której napis zaczyna się od `F1`–`F12` i spacji,
  wybiera ten klawisz.

Następujące symbole oznaczają plik pod kursorem w aktywnym panelu:

| Zapis | Zostaje zastąpiony przez |
|---|---|
| `!` | Nazwę bez rozszerzenia |
| `.!` | Rozszerzenie wraz z kropką |
| `!.!` | Całą nazwę |
| `!\` | Katalog, zakończony znakiem `/` |
| `!/` | Katalog, bez końcowego `/` |
| `!!` | Znak `!` |

Te same zapisy z `$` w miejscu `!` oznaczają plik w drugim panelu, więc własny znak `$` zapisuje się jako `$$`. `%1` to plik z listą zaznaczonych
nazw aktywnego panelu, a `%2` drugiego panelu.

`%3`–`%9` to wyrazy, o które Navigator pyta przy uruchomieniu pozycji. Wiersz `<Title` nadaje pytaniu tytuł, a
`<=text` wpisuje odpowiedź początkową.

Nazwy są w razie potrzeby cytowane dla powłoki, więc nie należy otaczać ich cudzysłowami. Polecenia są wykonywane
w powłoce konsoli, tak jakby zostały wpisane ręcznie.

## Powiązania plików

Pięć kolejnych plików w katalogu konfiguracji określa, jak obsługiwany jest każdy rodzaj pliku. Każdy z nich ma
sekcję dla każdej maski plików.

| Plik | Co określa | Gdzie się go edytuje |
|---|---|---|
| `extensions.ini` | Co `Enter` uruchamia dla pliku | *Opcje > Plik rozszerzeń* |
| `viewers.ini` | Co `F3` uruchamia zamiast podglądu | *Opcje > Programy podglądu* |
| `editors.ini` | Co `F4` uruchamia zamiast edytora | *Opcje > Edytory* |
| `quickrun.ini` | Co uruchamiają `Ctrl+Shift+F1`–`Ctrl+Shift+F10` | *Opcje > Plik szybkiego uruchamiania* |
| `highlight.ini` | Jak edytor i podgląd kolorują plik oraz opcje edytora dla niego | *Opcje > Plik podświetlania* |

`Alt+F3` zawsze używa własnego podglądu Navigatora. `Alt+F4` używa programu z `editors.ini`, gdy `F4` używa
edytora Navigatora, i odwrotnie; zob. [edytor](editor.md#otwieranie-pliku). Każdy plik jest zapisywany z przykładami
przy pierwszym uruchomieniu Navigatora. `highlight.ini` opisano w rozdziale [Podświetlanie
składni](editor.md#podświetlanie-składni).
