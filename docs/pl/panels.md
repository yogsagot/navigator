# Panele

Menedżer plików pokazuje obok siebie dwa panele, każdy z listą plików jednego katalogu. Jeden z nich jest aktywny:
ma pasek kursora, polecenia działają na jego plikach i zwykle proponują katalog drugiego panelu jako miejsce na
wynik.

![Panel: najpierw katalogi, potem pliki z ich rozmiarami, oraz trzy wiersze o pliku pod kursorem](shots/panel.svg)

## Poruszanie się

| Klawisz | Co robi |
|---|---|
| `Tab` | Przełącza do drugiego panelu |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Przesuwa kursor |
| `Enter` | Wchodzi do katalogu lub archiwum, uruchamia program albo otwiera plik |
| `Backspace`, `Ctrl+PgUp` | Przechodzi do katalogu nadrzędnego |
| `Ctrl+\` | Przechodzi do katalogu głównego |
| `Ctrl+R` | Odczytuje katalog ponownie |
| `Alt+Backspace` | Wyświetla listę katalogów, w których się było |
| `Alt+=` | Pokazuje ten sam katalog w drugim panelu |
| `Ctrl+U` | Zamienia panele miejscami |

Wpisywane litery trafiają do wiersza poleceń pod panelami; zobacz [wiersz poleceń](console.md).

Panel sam odczytuje swój katalog ponownie, gdy coś się w nim zmieni.

## Widoki

`Ctrl+Y` przełącza kolejno trzy widoki panelu:

![Panel w widoku szczegółowym: nazwa, rozmiar, atrybuty i data każdego pliku w kolumnach](shots/panel-detailed.svg)

- *Prosty*: nazwy i rozmiary.
- *Szczegółowy*: nazwy z rozmiarem, atrybutami, właścicielem i datą w kolumnach. `Alt+K` wybiera kolumny.
- *Lista*: same nazwy, w kilku kolumnach.

W widoku prostym i szczegółowym `Left` i `Right` przewijają długie nazwy. W widoku szczegółowym kliknięcie nagłówka
kolumny sortuje według tej kolumny, a drugie kliknięcie odwraca kolejność.

`Ctrl+H` pokazuje lub ukrywa pliki ukryte, a `Alt+I` pokazuje lub ukrywa wiersze pod listą.

## Sortowanie

`Alt+B` wybiera kolejność w panelu: według nazwy, rozszerzenia, rozmiaru, czasu, atrybutów, właściciela lub typu,
w każdym z dwóch kierunków, albo bez sortowania. Katalogi są wyświetlane przed plikami.

## Zaznaczanie plików

Polecenia działają na zaznaczonych plikach albo, gdy żaden nie jest zaznaczony, na pliku pod kursorem.

| Klawisz | Co robi |
|---|---|
| `Ins` lub `Space` przy pustym wierszu poleceń | Zaznacza lub odznacza plik i przesuwa kursor w dół |
| `Gray +` | Zaznacza pliki pasujące do maski |
| `Gray -` | Odznacza pliki pasujące do maski |
| `Gray *` | Odwraca zaznaczenie |
| `Ctrl+A` | Zaznacza wszystko |

Myszą środkowy przycisk zaznacza plik, a przeciąganie z nim zaznacza każdy mijany plik. `Shift` lub `Ctrl` z lewym
kliknięciem zaznacza pliki od kursora do klikniętego pliku.

Wiersze pod listą podają, ile plików jest zaznaczonych i jaki jest ich łączny rozmiar.

## Szybkie wyszukiwanie

`Ctrl+S` zaczyna wyszukiwanie po nazwie: wpisz pierwsze litery, a kursor przejdzie do pierwszej nazwy, która się od
nich zaczyna. Ponowne `Ctrl+S` przechodzi do następnej. `Esc` kończy wyszukiwanie; każdy inny klawisz kończy je i
robi to, co zwykle, więc `Enter` od razu wchodzi do znalezionego katalogu.

## Kopiowanie przez schowek

`Ctrl+C` kopiuje wybór, a `Ctrl+X` go wycina; `Ctrl+V` w innym katalogu wkleja tam pliki, pytając tak jak
[kopiowanie i przenoszenie](file-operations.md#kopiowanie-i-przenoszenie). `Esc` zapomina pliki. Te klawisze działają w panelu,
gdy wiersz poleceń jest pusty.

## Druga strona

Strona, która nie jest aktywna, może w miejscu panelu pokazywać coś innego:

| Klawisz | Co pokazuje |
|---|---|
| `Ctrl+T` | Drzewo katalogów |
| `Ctrl+Q` | Szybki podgląd pliku pod kursorem |
| `Ctrl+L` | [Informacje](#panel-informacyjny) o katalogu, dysku i pliku pod kursorem |

Ten sam klawisz przywraca panel. `Ctrl+F1` i `Ctrl+F2` ukrywają lewą i prawą stronę, `Ctrl+P` ukrywa stronę, która
nie jest aktywna, a `Alt+Left` i `Alt+Right` przesuwają przegrodę między stronami.

`Alt+F12` przełącza na kolumny Millera: rząd wąskich kolumn, po jednej dla każdego katalogu na ścieżce, z podglądem
tego, co jest pod kursorem.

![Kolumny Millera: katalog src, katalog navkit w nim z widget.py pod kursorem i początek tekstu widget.py](shots/miller.svg)

## Panel informacyjny

`Ctrl+L` umieszcza informacje o aktywnym panelu w miejscu drugiego panelu, a ponowne `Ctrl+L` przywraca panel.
Informacje podążają za aktywnym panelem, gdy się po nim poruszasz:

![Panel informacyjny: katalog i jego podsumowanie, plik pod kursorem z typem, rozmiarem, czasami, atrybutami, właścicielem i dowiązaniami, rozmiar dysku, wolne miejsce i etykieta oraz pamięć](shots/info-panel.svg)

- nazwa katalogu oraz liczba plików w nim i ich rozmiar;
- plik pod kursorem: jego typ, rozmiar, czasy, atrybuty, właściciel, liczba dowiązań i i-węzeł. Obraz, dźwięk,
  wideo, PDF i program dostają więcej: rozmiar w pikselach, długość, strumienie, strony albo biblioteki, których
  program potrzebuje. To, co dostaje dźwięk lub wideo, wymaga programu `ffprobe` z FFmpeg;
- system plików, na którym jest katalog: jego rozmiar, wolne miejsce oraz urządzenie lub etykieta. Na serwerze
  serwer i sposób nawiązania połączenia; w archiwum archiwum;
- pamięć komputera, ile mogą jeszcze użyć programy i ile zajmuje sam Navigator;
- plik informacyjny katalogu, `DirInfo` lub `File_ID.DIZ`, jeśli istnieje.

Gdy informacji jest więcej, niż się mieści, `Tab` przenosi do nich klawiaturę, aby przewijać je strzałkami, `PgUp`
i `PgDn`; przewija je też kółko myszy. Strona [Panel info](settings.md#panel-info) w ustawieniach wybiera, które
wiersze są pokazywane.

## Więcej niż jeden menedżer plików

`Ctrl+F3` otwiera kolejne okno menedżera plików. Przechodzenie między oknami opisuje strona [Okna](windows.md).

## Maski plików

Wiele okien przyjmuje maskę plików. Maska to jeden lub więcej wzorców oddzielonych `;`, gdzie `*` oznacza dowolny
tekst, a `?` dowolny pojedynczy znak. Wzorzec zaczynający się od `-` wyklucza to, do czego pasuje, a decyduje
ostatni wzorzec pasujący do nazwy: `*;-*.bak` to wszystkie pliki oprócz kopii zapasowych.

## Opcje panelu

`Alt+S` lub *Panel > Ustawienia panelu* ustala, jak aktywny panel wyświetla swoje pliki. Te same wybory dla
każdego nowego panelu są na stronie *Domyślne panele* w [ustawieniach](settings.md#domyślne-panele).

- *Sortuj wg* wybiera kolejność: według nazwy, rozszerzenia, rozmiaru, czasu, atrybutów, właściciela lub typu,
  albo bez sortowania. *Odwrotna kolejność* ją odwraca.
- *Rozmiar katalogów* oblicza rozmiar każdego katalogu i go pokazuje.
- *Bieżący plik*, *Zaznaczone pliki*, *Podsumowanie* i *Wolne miejsce* wybierają wiersze pokazywane pod listą.
- *Kolorowanie grup* koloruje pliki według ich typu.
- *Pierwsze wykonywalne* i *Pierwsze archiwa* wyświetlają te pliki przed pozostałymi.
- *Maska plików* ogranicza panel do plików pasujących do [maski](#maski-plików).

## Filtr

`Alt+Del` lub *Panel > Zaznaczanie > Filtr zaawansowany* wybiera, które pliki panel pokazuje, według ich
rozszerzeń. Okno wyświetla `*` i po jednej masce dla każdego rozszerzenia znalezionego w katalogu.

![Okno Filtr: po jednej masce dla każdego rozszerzenia w katalogu, dwie z nich oznaczone](shots/filter.svg)

- `Space` lub `Ins` oznacza maskę i przechodzi do następnej. `+` oznacza wszystkie, `-` żadnej, a `*` odwraca
  oznaczenie.
- *Pokaż* sprawia, że panel pokazuje oznaczone maski, albo maskę pod kursorem, gdy żadna nie jest oznaczona.
- *Ukryj* sprawia, że panel je pomija.
- *Zamknij* zamyka okno. Po *Pokaż* i *Ukryj* okno pozostaje otwarte, więc można dalej wybierać.

Wybranie `*` znów pokazuje wszystko.

## Wyszukiwanie plików

`Alt+F7` lub *Plik > Szukaj* wyszukuje pliki według nazwy i zawartości.

![Okno Znajdź plik: maska plików, szukany tekst, opcje i zakres](shots/find-file.svg)

- *Maska plików* określa, jakich nazw szukać. Zwykłe słowo bez `*` i bez kropki znajduje każdą nazwę, która się od
  niego zaczyna.
- *Szukany tekst* ogranicza wyszukiwanie do plików zawierających ten tekst. Pozostaw puste, aby szukać tylko po
  nazwie.

### Opcje

- *Zaawansowane* stosuje też ograniczenia ustawione przyciskiem *Kryteria*.
- *Wielkość liter* odróżnia w tekście wielkie litery od małych.
- *Rekurencyjnie* szuka także w podkatalogach.
- *Całe wyrazy* pomija tekst, który jest częścią dłuższego wyrazu.
- *Wyrażenie regularne* traktuje tekst jako wyrażenie regularne, dopasowywane przez granice wierszy.

### Zakres

- *Cały dysk* przeszukuje cały dysk, na którym jest panel.
- *Bieżący katalog* przeszukuje katalog panelu.
- *Wszystkie dyski* przeszukuje każdy dysk.

### Wyniki

Znalezione pliki są wyświetlane w panelu z tytułem *Szukaj:* i maską. Można je tam wyświetlać, edytować,
kopiować i usuwać jak każde inne pliki; wiersz pod panelem podaje, w którym katalogu jest każdy z nich. `Enter`
na `..` wraca do katalogu, z którego szukano.

### Wyszukiwanie zaawansowane

Przycisk *Kryteria* ustala ograniczenia, które obowiązują, gdy zaznaczone jest *Zaawansowane*:

- *Data po* i *Data przed* ograniczają pliki według czasu ich zmiany. Daty zapisuje się jako
  rok-miesiąc-dzień, na przykład `2026-01-31`.
- *Rozmiar większy niż* i *Rozmiar mniejszy niż* ograniczają je według rozmiaru.
- *Rodzaj* ogranicza je do plików wykonywalnych, dowiązań symbolicznych, plików ukrytych, plików tylko do odczytu
  lub uszkodzonych dowiązań.

*Wyczyść* usuwa wszystkie ograniczenia.

### Zamiana w plikach

`Alt+Shift+F7` otwiera to samo okno z jednym dodatkowym polem, *Zamień na*. Znajduje pliki w ten sam sposób i
zamienia tekst w każdym z nich.

## Tworzenie pliku listy

`Alt+L` lub *Panel > Utwórz plik listy* zapisuje nazwy zaznaczonych plików do pliku tekstowego.

![Okno Utwórz plik listy: nazwa listy, akcja dla każdego pliku i dwie opcje](shots/make-list.svg)

- *Nazwa pliku* to plik do zapisania. Jeśli już istnieje, pojawia się pytanie, czy go zastąpić, czy dopisać na
  jego końcu.
- *Akcja*, gdy jest wypełniona, zamienia listę w skrypt: jeden wiersz na plik, z nazwą pliku wstawioną w podany
  tekst. Kilka wierszy na plik oddziela się `;`.
- *Zapisuj ścieżki w pliku listy* zapisuje całą ścieżkę każdego pliku, a nie samą nazwę.
- *Ścieżki tylko gdy potrzebne* zapisuje ścieżkę tylko dla pliku, który nie jest w katalogu samego pliku listy.

W akcji te znaki oznaczają części nazwy każdego pliku:

| Wpisujesz | Staje się |
|---|---|
| `!` | Nazwą bez rozszerzenia |
| `.!` | Rozszerzeniem, z kropką |
| `!\` | Katalogiem pliku, zakończonym `/` |
| `!/` | Katalogiem pliku, bez końcowego `/` |
| `!!` | Znakiem `!` |

Do akcji bez żadnego z nich nazwa pliku jest dopisywana na końcu: `cp` staje się `cp name`.

## Zaznaczanie grupy

`Gray +` zaznacza pliki panelu pasujące do [maski plików](#maski-plików), a `Gray -` je odznacza. Są to też
pozycje *Zaznacz grupę* i *Odznacz grupę* w menu *Panel*.

![Okno Zaznacz z maską plików i opcją Oprócz maski](shots/select-group.svg)

*Oprócz maski* odwraca maskę: zaznaczane lub odznaczane są pliki, do których nie pasuje.

## Ustawienia kolumn

`Alt+K` lub *Panel > Ustawienia kolumn* wybiera, co widok szczegółowy pokazuje obok każdej nazwy: *Rozmiar*,
*Atrybuty*, *Dowiązania*, *Właściciel* i *Data*.

![Okno Ustawienia kolumn z zaznaczonymi polami Rozmiar i Data](shots/columns-setup.svg)

- *OK* pokazuje zaznaczone kolumny.
- *Krótki* pokazuje same nazwy.
- *Pełny* pokazuje wszystkie kolumny oprócz *Dowiązania*.

Kolumny, od których zaczyna nowy panel, są na stronie [Kolumny](settings.md#kolumny) w ustawieniach.

## Wyszukiwanie duplikatów

*Panel > Znajdź duplikaty* szuka w katalogu panelu i poniżej plików o tej samej zawartości i wyświetla je w
panelu, tak jak wyszukiwanie.

![Okno Znajdź duplikaty: maska plików dla obrazów, minimalny rozmiar i zaznaczone Szukaj w podkatalogach](shots/find-duplicates.svg)

- *Maska plików* wybiera, które pliki są porównywane.
- *Minimalny rozmiar* pomija mniejsze pliki.
- *Szukaj w podkatalogach* szuka także w katalogach poniżej.

Grupy, które marnują najwięcej miejsca, są pierwsze, a pliki jednej grupy pozostają razem bez względu na
sortowanie panelu. Nic nie jest zaznaczane: zaznacz kopie, których nie chcesz, i usuń je klawiszem `F8`.
Dowiązania symboliczne są pomijane, a dwie twardo dowiązane nazwy jednego pliku nie liczą się jako duplikaty.

## Panel z polecenia

`Alt+Y` lub *Panel > Panel z polecenia* uruchamia polecenie powłoki w katalogu panelu i wyświetla jako zawartość
panelu pliki, które ono wypisze, po jednej nazwie pliku w wierszu. Służy do poleceń, które odpowiadają na pytanie
„które pliki?”:

![Okno Panel z polecenia z wpisanym git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Wiersz poleceń zaczynający się od `|` robi to samo bez okna.

## Historia katalogów

`Alt+BkSp` lub *Panel > Historia katalogów* wyświetla katalogi, w których były panele, od ostatniego. *Przejdź*
otwiera katalog pod kursorem w aktywnym panelu, a *Usuń wpis* usuwa go z listy.

![Okno Historia katalogów: siedem katalogów, ostatnio odwiedzony pierwszy, oraz przyciski Przejdź, Usuń wpis i Anuluj](shots/directory-history.svg)

## Zapamiętywanie katalogu

*Panel > Zapamiętaj dla tego katalogu* zachowuje kolejność sortowania, widok i maskę plików, które panel teraz
pokazuje, i używa ich zawsze, gdy panel jest w tym katalogu. *Także dla jego podkatalogów* pokazuje tak samo każdy
katalog poniżej, chyba że któryś ma zapamiętane własne ustawienia.

*Lista zapamiętanych katalogów* pokazuje zapamiętane katalogi. `Enter` przechodzi do jednego z nich, a `Del` go
zapomina.
