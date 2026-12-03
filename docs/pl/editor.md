# Edytor

`F4` otwiera plik pod kursorem w edytorze. Każde polecenie jest też w menu *Edytor*, które jest na pasku menu, gdy
edytor jest otwarty.

![Edytor z plikiem Pythona: tekst w kolorach, a na dolnej ramce wiersz, kolumna, koniec wiersza i kodowanie](shots/editor.svg)

## Klawisze

| Klawisz | Co robi |
|---|---|
| `F2` | Zapisuje |
| `Shift+F2` | Zapisuje pod inną nazwą |
| `Ctrl+F4` | Zamyka edytor; jeśli tekst zmieniono, najpierw pyta |
| `Alt+Backspace` | Cofa |
| `Alt+Shift+Backspace` | Ponawia |
| `Ctrl+Y` | Usuwa wiersz |
| `Ctrl+Backspace` | Usuwa słowo na lewo |
| `Ctrl+N` | Wstawia wiersz |
| `F7`, `Ctrl+F7` | [Szukanie i zamiana](#szukanie-i-zamiana) |
| `Alt+G` | [Przejście do wiersza](#przejście-do-wiersza) |
| `Alt+PgUp` | Lista plików edytowanych wcześniej |

## Otwieranie pliku

| Klawisz lub pozycja | Co otwiera |
|---|---|
| `F4` | Plik pod kursorem |
| `Alt+F4`, `Ctrl+K`, *Plik > Edytuj > Inny edytor* | Plik pod kursorem w drugim edytorze: zobacz niżej |
| `Shift+F4`, *Plik > Edytuj > Nowy plik* | Plik, którego nazwę podasz w [oknie wyboru pliku](dialogs.md#wybieranie-pliku). Nazwa, której jeszcze nie ma, powstaje przy zapisie |
| *Plik > Edytuj > Otwórz* | Plik wybrany w oknie wyboru pliku, bez potrzeby menedżera plików. Nazwa, której jeszcze nie ma, powstaje przy zapisie |
| `Alt+PgUp` | Plik z listy plików edytowanych wcześniej |

`F4` używa edytora programu Navigator, a *Inny edytor* innego programu: tego, który `editors.ini` podaje dla pliku
([skojarzenia plików](user-menu.md#powiązania-plików)), a w przeciwnym razie listy edytorów zainstalowanych
w terminalu, takich jak `vim` czy `nano`; wybrany działa we własnym oknie. Gdy na stronie
[System](settings.md#system) ustawień odznaczone jest *Wbudowany edytor*, oba klawisze zamieniają się rolami: `F4`
uruchamia program z `editors.ini`, a w przeciwnym razie `$EDITOR`, zaś *Inny edytor* używa edytora programu
Navigator. `Ctrl+K` jest po to, że wiele menedżerów okien zamyka terminal na `Alt+F4`.

`F4` na katalogu otwiera jego [atrybuty pliku](file-operations.md#atrybuty-plików).

Plik edytowany wcześniej otwiera się tam, gdzie go zostawiono.

## Bloki i schowek

Aby zaznaczyć blok, przytrzymaj `Shift` podczas przesuwania kursora albo przeciągnij myszą.

| Klawisz | Co robi |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopiuje blok |
| `Shift+Del`, `Ctrl+X` | Wycina blok |
| `Shift+Ins`, `Ctrl+V` | Wkleja |
| `Ctrl+Del` | Usuwa blok |
| `Alt+Shift+I`, `Alt+Shift+O` | Zwiększa i zmniejsza wcięcie bloku |
| `Alt+Shift+U`, `Alt+Shift+L` | Zamienia litery bloku na wielkie, na małe |
| `Alt+T` | Sortuje wiersze bloku |
| `Alt+H` | Ukrywa lub pokazuje blok |

[Kopiowanie i wklejanie](clipboard.md) wyjaśnia, które klawisze kopiowania i wklejania działają w którym terminalu.

Podmenu *Opcje* przełącza zachowanie tego okna, na przykład automatyczne wcięcia, numery wierszy i podświetlanie
składni. To, z czym startuje nowy edytor, ustawia się na stronie [Edytor/podgląd](settings.md#edytorpodgląd)
ustawień.

## Szukanie i zamiana

`F7` szuka tekstu, a `Ctrl+F7` go zamienia. `Shift+F7` powtarza ostatnie szukanie, łącznie z zamianą.

Okno otwiera się z domysłem, czego szukasz: z zaznaczonym tekstem, jeśli mieści się w jednym wierszu, a w przeciwnym
razie ze słowem pod kursorem.

![Okno Zamień edytora: szukany tekst, nowy tekst, opcje, kierunek, zakres i początek](shots/editor-replace.svg)

- *Szukany tekst* to tekst, którego się szuka. `Down` w tym polu otwiera historię wcześniejszych wyszukiwań.
- *Nowy tekst*, przy zamianie, to to, co ma się znaleźć na jego miejscu.

### Opcje

- *Wielkość liter* odróżnia wielkie litery od małych.
- *Całe wyrazy* pomija dopasowanie, które jest częścią dłuższego słowa.
- *Pytaj przy zamianie* pyta przed każdą zamianą: *Tak*, *Nie*, *Wszystko* dla tej i każdej następnej albo
  *Anuluj*.

### Gdzie szukać

- *Kierunek*: *Do przodu* w stronę końca tekstu albo *Wstecz* w stronę jego początku.
- *Zakres*: *Globalnie* przeszukuje cały tekst, *Zaznaczony tekst* tylko zaznaczony blok.
- *Początek*: *Od początku* zaczyna od początku zakresu, *Od kursora* od kursora.

### Zamiana

*OK* zamienia pierwsze dopasowanie. *Zamień wsz.* zamienia wszystkie i podaje, ile ich zamieniono. Każdą zamianę
można cofnąć osobno.

### Pasek szukania

`Ctrl+F` i `Ctrl+R` otwierają zamiast okna pasek wewnątrz okna edytora. Szuka on w trakcie pisania, podświetla każde
dopasowanie na ekranie i potrafi szukać według wyrażenia regularnego.

## Przejście do wiersza

![Okno Idź do wiersza z liczbą 120, wpisaną ostatnio, w swoim polu](shots/go-to-line.svg)

`Alt+G` pyta o numer wiersza i stawia kursor w tym wierszu. Wiersze liczy się od 1. Okno otwiera się z liczbą
wpisaną ostatnio.

## Marginesy

![Okno Marginesy: lewy margines 0, prawy margines 72 i wcięcie akapitu 4](shots/margins.svg)

*Edytor > Akapit > Marginesy* ustawia trzy liczby, między którymi działa formatowanie akapitów. Dotyczą tylko tego
okna edytora; wartości początkowe pochodzą z ustawień edytora.

- *Lewy margines* to kolumna, od której zaczyna się każdy wiersz.
- *Prawy margines* to ostatnia kolumna, do której może sięgać wiersz.
- *Akapit* to kolumna, od której zaczyna się pierwszy wiersz akapitu.

Aby sformatować akapit, zaznacz go jako blok i naciśnij `Alt+J`, by go wyjustować, `Alt+L`, by wyrównać do lewego
marginesu, `Alt+R` do prawego albo `Alt+C`, by go wyśrodkować. Cały blok jest traktowany jako jeden akapit.

## Podświetlanie składni

Edytor i podgląd kolorują tekst programu, strony WWW, pliku konfiguracyjnego i wielu innych według tego, czym jest
każda część. To, jakie kolorowanie dostaje plik, rozstrzyga jego nazwa, w `highlight.ini`, a w przypadku skryptu
bez znanego rozszerzenia jego pierwszy wiersz, taki jak `#!/bin/sh`: *Opcje > Plik podświetlania* otwiera ten plik
w edytorze.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Każda sekcja to [maska plików](panels.md#maski-plików). Pierwsza sekcja, która pasuje do pliku i podaje `lexer`,
  wybiera język; plik, którego nie obejmuje żadna sekcja, zostaje do odgadnięcia przez Pygments.
- `lexer` podaje język tak, jak nazywa go Pygments (`python3 -m pygments -L lexers` je wypisuje). `none` niczego nie
  koloruje; `auto` pozwala Pygments odgadnąć język z nazwy i zawartości.
- Sekcja może też ustawić opcje edytora dla tych plików, pod nazwami, jakie mają w sekcji `[editor]` pliku
  `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` i inne. Każda pochodzi z pierwszej pasującej sekcji, która ją ustawia. Komentarze w samym pliku
  wymieniają je wszystkie. Plik edytowany wcześniej zachowuje opcje, z jakimi go zostawiono.

Dla jednego okna *Edytor > Typ pliku* (`Ctrl+Shift+H`) wybiera inny język, a *Edytor > Opcje > Podświetl składnię*
wyłącza i włącza kolorowanie. Kolory pochodzą z motywu.

## Podgląd obok

*Edytor > Opcje > Podgląd obok* (`Ctrl+Shift+P` albo `‖` na dolnej ramce) pokazuje plik Markdown lub HTML
wyrenderowany na prawo od jego tekstu, tak jak pokazuje go [widok znaczników](viewer.md#co-jest-pokazywane-w-szczególny-sposób)
klawisza `F3`, i nadąża za tym, co piszesz. Strona wyrenderowana podąża za tekstem: jej górą jest ta część, w której
leży pierwszy widoczny na ekranie wiersz tekstu. Przeciągnij linię między nimi, by poszerzyć którąś stronę; dwukrotne
kliknięcie znów dzieli je po równo. Dla innych plików pozycja jest wyszarzona. Plik otwiera się ponownie z podziałem
takim, jaki zostawiono.

![Edytor z plikiem Markdown: tekst po lewej, te same notatki wyrenderowane po prawej](shots/editor-preview.svg)

## Serwery języka

Serwer języka to program, który rozumie jeden język -- Python, C, Rust, Go, TypeScript i inne -- i mówi, co jest nie
tak z tekstem w trakcie jego pisania. Gdy *Edytor > Opcje > Serwer języka* jest włączone, edytor otwiera tekst na
serwerze dla danego rodzaju pliku, wysyła mu to, co piszesz, i podkreśla to, co zgłasza serwer. Przy włączonych
*Numery wierszy* znak obok numeru pokazuje wiersz: z błędem, ostrzeżeniem lub uwagą.

Serwer zna też nazwy w tekście: gdzie każda jest zdefiniowana, gdzie jest używana i czym jest.

| Klawisz | Co robi |
|---|---|
| `Alt+Down` | Przechodzi do następnego problemu, po ostatnim znów do pierwszego; jego komunikat pojawia się przy okazji |
| `Alt+Up` | Przechodzi do poprzedniego |
| `F12` | Przechodzi tam, gdzie zdefiniowano nazwę pod kursorem, otwierając jej plik, jeśli jest to inny plik -- w projekcie w karcie okna projektu; kilka miejsc jest proponowanych w oknie |
| `Shift+F12` | Każde miejsce, w którym używana jest nazwa pod kursorem, w oknie; wybierz jedno, by tam przejść |
| `Ctrl+Alt+Left` | Wraca tam, skąd wykonano ostatnie `F12` lub przejście do odwołania; ponownie -- do wcześniejszego |
| `Ctrl+Shift+I` | To, co serwer mówi o nazwie pod kursorem -- jej typ, dokumentację -- obok niej, do następnego klawisza |
| `Ctrl+Space` | Nazwy, które mogą stać w miejscu kursora, w oknie pod nim; pisanie zawęża listę, `Enter` wstawia wybraną w miejsce zaczętej nazwy. Jedyna pasująca wchodzi od razu |
| `Ctrl+Shift+Space` | Wywołanie, w którym jest kursor: jego parametry, z wyróżnionym tym, który właśnie się wpisuje |
| `Ctrl+Alt+L` | Układa tekst tak, jak robi to serwer: wcięcia, odstępy, podziały wierszy. Przy zaznaczonym bloku tylko jego wiersze, jeśli serwer to potrafi |
| `Shift+F6` | Zmienia nazwę pod kursorem: pyta o nową nazwę, a potem zmienia ją wszędzie, gdzie jest używana |
| `Alt+Enter` | To, co serwer proponuje tu zrobić -- naprawić problem pod kursorem, uporządkować importy -- w oknie; wybierz jedną pozycję, by ją wykonać |

To, co te polecenia zmieniają, zmienia się w edytorze, nigdy wprost na dysku: plik, którego dotyczy zmiana, a który
nie jest otwarty, otwiera się we własnym oknie z tekstem zmienionym i niezapisanym, więc można go obejrzeć
i zapisać -- albo tam cofnąć zmianę, jeden krok dla każdego pliku. Uzupełnienie, które wymaga importu, przynosi go ze sobą,
w tym samym kroku cofania.

Część z tego pojawia się sama w trakcie pisania: po `.` otwiera się okno nazw, a po `(` parametry wywołania pojawiają
się obok kursora i podążają za tobą od jednego do następnego, gdy wpisujesz przecinki -- o tym, które znaki to robią,
decyduje serwer.

Wszystkie są w *Edytor > Serwer języka* oraz, po kliknięciu prawym przyciskiem w tekście, w *Narzędzia serwera
języka*, razem z *Problemy* (`Ctrl+Alt+P`), które wypisuje każdy problem w oknie, by wybrać jeden z nich.
Zatrzymanie myszy na podkreślonym słowie też pokazuje jego komunikat. `Ctrl+Shift+I` i `Ctrl+Shift+Space` docierają
do programu Navigator tylko w terminalu, który obsługuje protokół klawiatury kitty; gdzie indziej używaj menu.

Dla nowego edytora opcja jest wyłączona; *Serwer języka* w *Opcje > Konfiguracja > Edytor/podgląd* włącza ją dla
każdego. To, który serwer działa dla którego pliku, ustala `lsp.ini` obok `navigator.ini`, który otwiera *Opcje >
Plik serwerów języka*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Każda sekcja to [maska plików](panels.md#maski-plików); pierwsza, która pasuje do pliku, wybiera serwer.
- `command` to wiersz poleceń serwera. Puste albo `none` oznacza brak serwera dla tych plików.
- `language` to nazwa języka, pod jaką znają go serwery.
- `roots` podaje pliki lub foldery, które wyznaczają główny folder projektu, szukane od folderu pliku w górę. Serwer
  jest uruchamiany raz dla każdego projektu, wspólny dla wszystkich jego plików, i zatrzymywany minutę po zamknięciu
  ostatniego pliku.

Plik wymienia typowe serwery: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` i `jdtls`. Nie są częścią programu Navigator: zainstaluj te, których
chcesz. O serwerze, który nie jest zainstalowany, informuje się raz, gdy plik po raz pierwszy go potrzebuje. Na
serwerze otwierane są tylko pliki na dysku; plik na napędzie zdalnym lub w archiwum jest edytowany jak dotąd.

## Projekty

![Projekt: drzewo jego folderu po lewej, dwa pliki w kartach i tekst drugiego z nich](shots/project.svg)

*Plik > Projekty > Otwórz* wybiera folder z [drzewa](trees.md#zmiana-katalogu) i otwiera go jako projekt: okno
edytora z plikami folderu w drzewie po lewej i kartą dla każdego otwartego pliku nad tekstem. Folder może być na
dysku albo gdziekolwiek, dokąd sięga panel, na przykład na serwerze SFTP, w archiwum lub w kontenerze; plik z innego
napędu jest pobierany i odsyłany z powrotem przy zapisie, tak jak robi tam `F4`.

| Klawisz lub mysz | Co robi |
|---|---|
| `Enter` lub dwukrotne kliknięcie pliku w drzewie | Otwiera go w karcie albo wysuwa jego kartę na wierzch |
| `Enter` na katalogu, `+`, `-` | Otwiera lub zamyka gałąź |
| `Alt+F1` | Przechodzi między drzewem a tekstem |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Następna karta, poprzednia |
| Kliknięcie karty | Pokazuje jej plik |
| Kliknięcie `×` karty | Zamyka ją; jeśli tekst zmieniono, najpierw pyta |
| Przeciąganie karty | Przesuwa ją wzdłuż paska |
| Kliknięcie karty prawym przyciskiem | *Zamknij*, *Zamknij wszystkie*, *Zamknij pozostałe* |
| Przeciąganie linii między drzewem a tekstem | Poszerza lub zwęża drzewo; dwukrotne kliknięcie przywraca je |
| `Ctrl+R`, `Ctrl+H` w drzewie | Ponownie wczytuje drzewo; pokazuje lub ukrywa pliki z kropką |

Każda karta ma własny kursor, blok, znaczniki i historię cofania, a `F2`, szukanie i menu *Edytor* działają na
pokazanej karcie. `Ctrl+F2` zapisuje każdą zmienioną kartę. Zamknięcie okna pyta po kolei o każdy zmieniony plik.

*Plik > Projekty > Lista* wypisuje wcześniej otwierane projekty, od najnowszego, tak jak lista plików edytowanych
wcześniej (`Space` przypina jeden, `Delete` go zapomina). Projekt otwiera się ponownie tak, jak go zostawiono: jego
karty, ta pokazana, miejsce w każdym pliku, szerokość drzewa i jego otwarte gałęzie. Pięć ostatnio otwartych
projektów jest też wymienionych na końcu samego menu *Projekty*, ponumerowanych od `1` do `5`.
