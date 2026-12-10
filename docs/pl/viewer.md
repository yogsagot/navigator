# Podgląd plików

`F3` pokazuje plik pod kursorem, nie zmieniając go. Otwiera się od razu, niezależnie od wielkości pliku.

![Podgląd pliku Pythona z pokolorowanym tekstem i miejscem w pliku na dolnej ramce](shots/viewer.svg)

## Klawisze

| Klawisz | Działanie |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Przewijanie |
| `F2` | Zawijanie długich wierszy albo jego wyłączenie |
| `F4` | Przełączanie między trybem tekstowym, szesnastkowym i zrzutem |
| `F5` | Przejście pod adres |
| `F6` | Zmiana filtru znaków |
| `F7` | Wyszukiwanie; `Shift+F7` szuka ponownie, `Ctrl+F7` wstecz |
| `Shift+F3` | Pokazanie pliku Markdown, HTML lub podobnego jako sformatowanej strony albo jako źródła |
| `Shift+F4` | Edycja pliku |
| `Shift+F5` | Zapisanie pliku pod inną nazwą |
| `Shift+F6` | Wybór kodowania, w którym odczytywany jest tekst |
| `Ctrl+T` | Śledzenie końca rosnącego pliku |
| `Ctrl+G` | Pokazanie tylko wierszy zawierających tekst |
| `Alt+PgDn` | Lista wcześniej oglądanych plików |
| `Esc`, `F3` | Zamknięcie podglądu |

![Ten sam plik w trybie szesnastkowym: przesunięcie, bajty i odpowiadające im znaki](shots/viewer-hex.svg)

Te same polecenia są w menu *Podgląd*, które pojawia się na pasku menu, gdy podgląd jest otwarty.

W trybie szesnastkowym można zmieniać bajty: wpisz na nich cyfry szesnastkowe albo naciśnij `Tab` i wpisuj znaki.
`Shift+F2` zapisuje zmiany do pliku.

## Otwieranie pliku

| Klawisz lub pozycja | Działanie |
|---|---|
| `F3`, *Plik > Podgląd > Jak jest* | Pokazuje plik pod kursorem w sposób najlepszy dla jego rodzaju, opisany niżej |
| `Alt+F3`, *Plik > Podgląd > Inny podgląd* | Pokazuje go w podglądzie Navigatora, nigdy jako tabelę, archiwum ani programem z `viewers.ini` |
| *Plik > Podgląd > Jako tekst*, *Jako hex* | Otwiera podgląd w trybie tekstowym lub szesnastkowym |
| *Plik > Podgląd > Jako baza danych* | Otwiera plik dBase lub SQLite jako [tabelę](#tabele), niezależnie od jego nazwy |
| *Plik > Podgląd > Jako arkusz* | Otwiera plik CSV lub TSV jako tabelę |
| *Plik > Podgląd > Otwórz* | Pokazuje plik wybrany w [oknie wyboru pliku](dialogs.md#wybieranie-pliku), bez potrzeby menedżera plików |
| `Alt+PgDn` | Pokazuje plik z listy wcześniej oglądanych plików |

`F3` otwiera plik dBase, SQLite lub CSV jako tabelę i wchodzi do wnętrza archiwum, tak jak `Enter`. W pozostałych
przypadkach, gdy `viewers.ini` wskazuje program dla danego pliku, pokazuje go ten program
([powiązania plików](user-menu.md#powiązania-plików)); w przeciwnym razie robi to podgląd Navigatora. Gdy pole
*Wbudowany podgląd* na stronie [System](settings.md#system) ustawień jest odznaczone, `F3` uruchamia program z
`viewers.ini`, a w razie jego braku `$PAGER`.

`F3` na katalogu oblicza rozmiar całej jego zawartości.

## Co jest pokazywane w szczególny sposób

Niektóre pliki są pokazywane inaczej niż jako ich tekst. `Shift+F3` lub *Podgląd > Renderowany widok* przełącza
między takim widokiem a tekstem samego pliku; znacznik na dolnej ramce, na przykład `{Markdown}`, jest przekreślony,
gdy widać tekst, a kliknięcie go również przełącza widok.

![Plik Markdown pokazany jako strona: podkreślony nagłówek, akapit, lista z punktorami i tabela, a na dolnej ramce {Markdown}](shots/markup-view.svg)

- **Markdown i HTML** są pokazywane jako strona: nagłówki, listy, tabele, cytaty i bloki kodu są
  rozmieszczone, a akapity dopasowane do szerokości okna. Terminal może otworzyć odnośnik na stronie.
  Wyszukiwanie przez `F7` przeszukuje tekst samego pliku i pokazuje znalezione miejsce na stronie.
- Z [wtyczką](plugins.md) *documents* jako strona pokazywane są też **pliki reStructuredText, EPUB, Word i OpenDocument**, a **PDF**
  jako jego tekst, strona po stronie: obrazy w nim są pomijane, a `F7` nie znajduje tekstu PDF-a, który jest w pliku
  spakowany.
- **Grafika ANSI** (`.ans`) jest malowana w jej własnych kolorach, tak jak rysował ją ekran DOS-u lub BBS: jej bloki
  i linie ze strony kodowej 437, jej szesnaście kolorów VGA i jej ruchy kursora. `Shift+F3` pokazuje zamiast tego jej
  kody sterujące.
- **Obraz** jest rysowany jako obraz w terminalu, który to potrafi, przez protokół graficzny kitty lub sixel.
  Większość rodzajów obrazów wymaga pakietu Pythona Pillow (`pip install navigator-fm[images]`); bez niego rysowany
  jest tylko PNG w kitty. W pozostałych przypadkach pokazywane są bajty obrazu. Opcja `--graphics` w
  [wierszu poleceń](command-line.md#kolory-i-znaki) określa, co potrafi terminal, gdy zapytanie go zawodzi.
- **JSON, YAML, TOML, XML i listy właściwości** (property lists) otwierają się jako tekst, a `Shift+F3` pokazuje je
  jako [drzewo danych](#drzewo-danych).
- **Pliki dBase, SQLite i CSV** otwierają się jako [tabela](#tabele) rekordów we własnym oknie.

Plik większy niż 4 MB, a obraz większy niż 64 MB, jest pokazywany jako tekst. Ustawienia
[Typy podglądu](settings.md#typy-podglądu) określają, które rodzaje są pokazywane w szczególny sposób i według
jakich masek plików.

## Szybki podgląd

`Ctrl+Q` pokazuje plik pod kursorem w miejscu drugiego panelu i podąża za kursorem, gdy ten się przesuwa. `Tab`
przenosi klawiaturę do podglądu, gdzie działają klawisze podglądu.

![Szybki podgląd w miejscu prawego panelu: tekst pliku LICENSE spod kursora lewego panelu](shots/quick-view.svg)

## Wyszukiwanie

`F7` przeszukuje plik. `Shift+F7` szuka ponownie, a `Ctrl+F7` szuka wstecz.

![Okno wyszukiwania w podglądzie: tekst, ten sam tekst jako bajty szesnastkowe, opcje i kierunek](shots/viewer-find.svg)

- *Szukaj* to szukany tekst. *Hex* to to samo wyszukiwanie zapisane jako bajty w cyfrach szesnastkowych; wpisz
  w tym polu, które lepiej pasuje do tego, czego szukasz.
- *Wielkość liter* odróżnia wielkie litery od małych.
- *Całe wyrazy* pomija tekst tam, gdzie jest częścią dłuższego wyrazu.
- *Kierunek*: *Do przodu* ku końcowi pliku albo *Wstecz* ku jego początkowi.

Wyszukiwanie w dużym pliku pokazuje postęp, a *Zatrzymaj*, `Esc` lub `Enter` je kończy.

## Przejście pod adres

`F5` w trybie szesnastkowym pyta o *Adres*, czyli pozycję w pliku zapisaną szesnastkowo, i pokazuje plik od tego
miejsca.

## Filtrowanie wierszy

`Ctrl+G` lub *Podgląd > Filtruj wiersze* pokazuje tylko wiersze zawierające dany tekst.

![Okno Filtruj wiersze: tekst error oraz opcje Wyrażenie regularne, Wielkość liter i Odwróć](shots/filter-lines.svg)

- *Wyrażenie regularne* traktuje tekst jako wyrażenie regularne.
- *Wielkość liter* odróżnia wielkie litery od małych.
- *Odwróć (wiersze niepasujące)* pokazuje wiersze, które go nie zawierają.

## Drzewo danych

`Shift+F3` na pliku JSON, YAML, TOML, XML lub liście właściwości pokazuje jego dane jako drzewo, a ponowne
`Shift+F3` wraca do tekstu. Wiersz na dole to ścieżka węzła pod kursorem.

![Drzewo danych pliku JSON: klucze i wartości, rozwinięte gałęzie panels i servers, a na dole .panels, ścieżka węzła pod kursorem](shots/data-tree.svg)

| Klawisz | Działanie |
|---|---|
| `F7` | Przeszukanie kluczy i wartości; `Shift+F7` szuka ponownie |
| `Ctrl+S` | Znalezienie klucza w trakcie wpisywania |
| `Ctrl+Ins` | Skopiowanie ścieżki węzła do schowka |
| `Ctrl+Shift+C` | Skopiowanie wartości węzła do schowka |
| `Shift+F4` | Edycja pliku |
| `Esc` | Zamknięcie okna |

Menu *Dane* ma te same polecenia oraz *Rozwiń wszystko*.

## Przeszukiwanie tabeli

`F7` w tabeli przeszukuje rekordy w poszukiwaniu tekstu. `Shift+F7` powtarza wyszukiwanie.

- *Szukany tekst* to tekst, którego szukasz.
- *Wielkość liter* odróżnia wielkie litery od małych.
- *Zakres*: *W bieżącym polu* szuka tylko w kolumnie, w której jest kursor, *We wszystkich polach* w każdej
  kolumnie.
- *Kierunek*: *Do przodu* od kursora ku ostatniemu rekordowi, *Wstecz* ku pierwszemu albo *Od początku* od
  pierwszego rekordu.

## Tabele

Plik dBase, SQLite lub CSV otwiera się jako tabela rekordów.

![Plik CSV jako tabela: wiersz nagłówka z pięcioma kolumnami, osiem rekordów i 1/8 na dolnej ramce](shots/table-view.svg)

- `F2` pokazuje strukturę tabeli: jej pola i ich typy.
- `F3` na polu memo pokazuje tekst notatki w oknie, gdzie działają klawisze podglądu.
- `F6` na pliku SQLite pyta o zapytanie. Uruchamiane jest tylko zapytanie odczytujące; plik nigdy nie jest
  zmieniany.
- `Shift+F6` na pliku CSV lub TSV ustala, jak jest dzielony na komórki: *Separator* (*Przecinek*, *Średnik*,
  *Tabulator*, *Kreska pionowa* albo *Inny* ze znakiem wpisanym obok), czy *Pierwszy wiersz to nagłówek*, oraz
  *Kodowanie*.
