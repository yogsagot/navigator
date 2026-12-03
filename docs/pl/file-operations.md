# Operacje na plikach

Kopiowanie, przenoszenie, tworzenie dowiązań, dzielenie i kodowanie działają na wyborze: zaznaczonych plikach
aktywnego panelu albo na pliku pod kursorem, gdy nic nie jest zaznaczone. Większość z nich jako miejsce na wynik
proponuje katalog drugiego panelu.

## Kopiowanie i przenoszenie

`F5` kopiuje wybór, a `F6` zmienia jego nazwę lub go przenosi. Oba klawisze otwierają to samo okno: wiersz z
miejscem docelowym, tryby kopiowania i cztery opcje.

![Okno Kopiuj: dokąd kopiować, co zrobić z plikami, które już tam są, i cztery opcje](shots/copy.svg)

### Dokąd

To, co zostanie wpisane w wierszu, decyduje o tym, co się stanie:

| Wpisujesz | Co to oznacza |
|---|---|
| Istniejący katalog albo nazwę zakończoną na `/` | Pliki trafiają do tego katalogu |
| Nazwę z `*` lub `?` | Każdy plik otrzymuje w miejscu docelowym nazwę według tej maski |
| Inną nazwę, gdy wybrany jest jeden plik | Nowa nazwa pliku |
| Inną nazwę, gdy wybranych jest kilka plików | Katalog, który zostanie utworzony i do którego trafi kopia |

Maska jest stosowana osobno do nazwy i do rozszerzenia: `*.bak` nadaje każdemu plikowi rozszerzenie `bak`. Maska
bez kropki obejmuje całą nazwę, więc `*` zostawia każdą nazwę bez zmian.

`F10` albo przycisk *Drzewo* pozwala wybrać katalog z drzewa. `Down` w wierszu otwiera historię miejsc, do
których wcześniej kopiowano.

### Co zrobić z plikami, które już tam są

| Tryb | Co robi |
|---|---|
| *Nadpisuj wszystkie istniejące pliki* | Zastępuje je bez pytania |
| *Dopisuj do wszystkich istniejących* | Dopisuje każdy plik na końcu pliku, który już tam jest |
| *Pytaj o nadpisanie* | Pyta o każdy z nich. Odpowiedź można zastosować do wszystkich pozostałych |
| *Pomijaj wszystkie istniejące* | Zostawia je w spokoju i kopiuje pozostałe |
| *Odświeżaj stare pliki* | Zastępuje plik tylko wtedy, gdy kopiowany plik jest nowszy |

Gdy pojawia się pytanie, przycisk *Przemianuj* pozwala zamiast tego nadać kopii inną nazwę.

### Opcje

- *Sprawdzaj wolne miejsce* przerywa przed kopiowaniem, gdy w miejscu docelowym jest za mało miejsca.
- *Zachowaj atrybuty* zachowuje w kopiach uprawnienia, właściciela i czasy. To, czego nie udało się zachować,
  zostaje zgłoszone; samo kopiowanie mimo to się udaje.
- *Idź za dowiązaniami* kopiuje to, na co wskazuje dowiązanie, a nie samo dowiązanie.
- *Usuń pliki źródłowe* usuwa oryginały po ich skopiowaniu, co zamienia kopiowanie w przenoszenie.

Tryb i opcje są pamiętane do wyjścia z programu Navigator.

### W trakcie

Okno postępu pokazuje szybkość i pozostały czas. *W tle* odsyła kopiowanie w tło, aby można było dalej pracować:
na pasku menu pojawia się procent, a kliknięcie go przywraca okno. Jeśli kopiowanie ma pytanie, gdy jest w tle,
przy procencie pojawia się `?` i operacja czeka na odpowiedź. *Stop* pyta przed porzuceniem kopiowania.

Skopiowane pliki tracą zaznaczenie; pominięte pozostają zaznaczone.

`Ctrl+Z` cofa kopiowanie; zob. [Cofanie](#cofanie).

## Tworzenie katalogu

`F7` tworzy katalog w aktywnym panelu. Wpisanie ścieżki takiej jak `a/b/c` tworzy każdy katalog po drodze, a
kilka nazw rozdzielonych `;` tworzy kilka katalogów.

![Okno Utwórz katalog z wierszem na nazwę](shots/make-directory.svg)

## Szybka zmiana nazwy

`Shift+F6` albo *Plik > Narzędzia nazw > Szybka zmiana nazwy* pyta w małym oknie o nową nazwę pliku pod kursorem.
Zmienia nazwę jednego pliku w miejscu, w którym się znajduje; aby przenieść plik albo zmienić nazwy kilku plików
według maski, należy użyć `F6`.

## Zmiana nazw grupy

`Alt+A` albo *Plik > Narzędzia nazw > Zmiana nazw grupy* zmienia nazwy zaznaczonych plików według jednego wzorca.
Lista w dolnej połowie pokazuje każdą nową nazwę, zanim cokolwiek zostanie zrobione, a wiersz pod nią mówi, co
jest nie tak, gdy nazwy nie można użyć: nazwa pusta, nazwa zawierająca `/`, dwa pliki z tą samą nazwą albo nazwa
już zajęta.

![Okno Zmiana nazw grupy: maski, wyszukiwanie i zamiana, opcje, licznik oraz lista starych i nowych nazw](shots/multi-rename.svg)

Nowa nazwa powstaje w trzech krokach.

**Maski.** *Maska nazwy* buduje nazwę, a *Maska rozszerzenia* rozszerzenie. Tekst jest brany dosłownie, a symbol
zastępczy w nawiasach kwadratowych zostaje zastąpiony:

| Symbol zastępczy | Oznacza |
|---|---|
| `[N]` | Starą nazwę bez rozszerzenia |
| `[N3]` | Jej trzeci znak |
| `[N2-5]` | Jej znaki od drugiego do piątego |
| `[N2-]` | Od drugiego znaku do końca |
| `[N2,4]` | Cztery znaki od drugiego |
| `[N-3-]` | Trzy ostatnie znaki |
| `[E]` | Stare rozszerzenie, przycinane w ten sam sposób |
| `[P]` | Nazwę katalogu, w którym jest plik, przycinaną w ten sam sposób |
| `[C]` | Licznik, według pól *Licznik*, *Krok* i *Cyfry* |
| `[C10+5:3]` | Licznik, który zaczyna od 10, rośnie o 5 i ma trzy cyfry: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Datę i czas modyfikacji pliku |
| `[[]` `[]]` | Znak `[` i znak `]` |

Pusta maska rozszerzenia zostawia nazwę bez kropki.

**Wyszukiwanie i zamiana.** *Szukaj* i *Zamień na* działają na całej nazwie utworzonej przez maski.

- *Wyrażenie regularne* traktuje szukany tekst jako wyrażenie regularne; zamiennik może wtedy używać `\1` dla grupy.
- *Wielkość liter* odróżnia wielkie litery od małych.
- *Tylko pierwsze* zastępuje w każdej nazwie jedno dopasowanie, a nie wszystkie.

**Wielkość liter.** *Bez zmian*, *małe*, *WIELKIE*, *Każde Słowo* lub *Pierwsza duża*.

*Oczyść nazwy* naprawia nazwy przed tymi trzema krokami: bajty, które nie są UTF-8, są odczytywane w kodowaniu wybranym
w polu *Strona kodowa*, znaki sterujące stają się `_`, a nazwy w jednym katalogu różniące się tylko wielkością liter
zostają ponumerowane.

Plik, którego nazwa wychodzi taka sama, zostaje pominięty. Nazwy, które zamieniają się między plikami, `a` na `b`
i `b` na `a`, są zmieniane poprawnie.

### Nazwy wymagające oczyszczenia

*Plik > Narzędzia nazw > Zaznacz błędne nazwy* zaznacza w panelu każdy plik, którego nazwę zmieniłaby opcja
*Oczyść nazwy*: nazwę, która nie jest poprawnym UTF-8, nazwę zapisaną w rozłożonej postaci Unicode, nazwę ze
znakiem sterującym oraz nazwy różniące się od innej tylko wielkością liter. `Alt+A` z zaznaczonym polem *Oczyść
nazwy* zmienia je następnie.

## Usuwanie

`F8` albo `Del` przy pustym wierszu poleceń usuwa wybór po zadaniu pytania. `Shift+F8`, `Shift+Del` albo *Plik >
Usuń pojedynczy plik* usuwa plik pod kursorem bez względu na to, co jest zaznaczone.

![Okno Usuwanie z pytaniem, czy usunąć plik, i opcją Rekurencyjnie](shots/erase.svg)

- *Rekurencyjnie* usuwa katalogi z całą zawartością bez pytania o każdy z nich.
- *Przenieś do Kosza* jest widoczne, gdy używany jest [Kosz](drives.md#kosz). Gdy pole nie jest zaznaczone,
  pliki są usuwane na zawsze.

Bez opcji *Rekurencyjnie* pojawia się pytanie o katalog, który nie jest pusty, i o pliki, do których nie można
pisać; każdą odpowiedź można zastosować do wszystkich pozostałych. To, które pytania w ogóle padają, ustawia się
na stronie [Potwierdzenia](settings.md#potwierdzenia) ustawień.

Długie usuwanie można odesłać w tło, tak jak kopiowanie.

## Cofanie

`Ctrl+Z` albo *Plik > Cofnij operację* cofa ostatnią operację na plikach, a ponowne naciśnięcie poprzednią, do
pięćdziesięciu wstecz. Najpierw mówi, co zamierza zrobić, i pyta.

| Operacja | Co robi cofnięcie |
|---|---|
| Kopiowanie, `F5` lub wklejenie | Usuwa to, co utworzyło kopiowanie, ale tylko pliki, które od tego czasu się nie zmieniły: na dysku do Kosza, gdzie indziej na zawsze |
| Przeniesienie, `F6` lub wycięcie i wklejenie | Przenosi pliki z powrotem |
| Zmiana nazwy, `F6`, `Alt+F6`, `Shift+F6` lub `Alt+A` | Przywraca stare nazwy |
| Usunięcie do [Kosza](drives.md#kosz) | Przywraca pliki z Kosza |
| Nowy katalog utworzony przez `F7` | Usuwa go, jeśli nadal jest pusty |

Plik zastąpiony przez kopiowanie lub przeniesienie przepada na zawsze, a pytanie mówi, ile ich było. Nie można
cofnąć usunięcia na zawsze, zmiany atrybutów ani tworzenia dowiązań, ani też kopiowania czy przenoszenia do
archiwum lub z archiwum. Lista operacji trwa do zamknięcia programu Navigator i jest wspólna dla wszystkich okien
menedżera plików. Gdy w wierszu poleceń jest tekst, `Ctrl+Z` należy do wiersza poleceń.

## Atrybuty plików

`Alt+E` zmienia atrybuty wyboru. Stosowane jest tylko to, co zostanie zmienione, więc pliki różniące się pod innymi
względami zachowują swoje różnice. *Rekurencja* stosuje zmianę także do wszystkiego wewnątrz katalogów.

![Okno Atrybuty pliku na stronie Tryb: bity uprawnień, tryb ósemkowy, użytkownik, grupa i data](shots/file-attributes.svg)

- *Tryb* zawiera uprawnienia: siatkę odczytu, zapisu i wykonania dla właściciela, grupy i pozostałych, to samo w
  postaci liczby ósemkowej, właściciela i grupę oraz datę i czas. W siatce `R`, `W` i `X` zaznaczają cały wiersz.
- *ACL* wymienia wpisy kontroli dostępu wykraczające poza tryb oraz pozwala je dodawać, edytować i usuwać.
- *Xattr* wymienia atrybuty rozszerzone.
- *Flagi* zawiera flagi systemu plików, takie jak niezmienność (immutable) i tylko dopisywanie (append-only).

Pole pokazujące `?` oznacza, że pliki różnią się w tym miejscu; pozostawienie go bez zmian zachowuje każdy plik
takim, jaki jest.

### Wpisy ACL

*Dodaj* i *Edytuj* na stronie *ACL* otwierają jeden wpis. *Typ* mówi, czy wpis dotyczy użytkownika, czy grupy,
*Nazwa* wybiera którego, a *Uprawnienia* to *Odczyt*, *Zapis* i *Wykon.* Pole *Domyślny, dziedziczony przez nowe
pliki* czyni go wpisem domyślnym katalogu: to, co zostanie utworzone w katalogu, dziedziczy ten wpis.

### Atrybuty rozszerzone

*Dodaj* i *Edytuj* na stronie *Xattr* otwierają jeden atrybut: pola *Nazwa* i *Wartość*. Wartość to tekst albo
`0x`, po którym następują cyfry szesnastkowe, albo `0s`, po którym następuje base64. Cudzysłów wokół wartości
sprawia, że pozostaje ona tekstem.

## Dowiązania

`Shift+F5` tworzy dowiązania do wyboru w podanym katalogu.

![Okno Utwórz dowiązanie: gdzie trafia dowiązanie, symboliczne czy twarde, i opcja Względne](shots/links.svg)

- *Symboliczne* tworzy mały plik zawierający ścieżkę oryginału. Może wskazywać na katalog i na inny dysk.
- *Twarde* nadaje plikowi drugą nazwę. Działa tylko dla plików i tylko w obrębie tego samego systemu plików.
- *Względne* zapisuje ścieżkę względem dowiązania, dzięki czemu dowiązanie i oryginał można przenosić razem.
  Dotyczy tylko dowiązań symbolicznych.

*Plik > Dowiązania* oferuje więcej: edycję celu dowiązania, zamianę dowiązań na względne lub bezwzględne,
zaznaczanie zerwanych dowiązań i pokazywanie wszystkich nazw pliku z dowiązaniami twardymi.

### Zmiana celu dowiązań

*Plik > Dowiązania > Edytuj cel* zmienia wybrane dowiązania symboliczne.

- Gdy wybrane jest jedno dowiązanie, wiersz zawiera jego cel do edycji. *Względne* zapisuje nowy cel względem
  dowiązania.
- Gdy wybranych jest kilka, *Szukaj* i *Zamień na* zmieniają tę samą część każdego celu, czego potrzebuje
  przeniesione drzewo katalogów.

*Uczyń względnym* i *Uczyń bezwzględnym* przepisują cel każdego wybranego dowiązania na drugi sposób, tak aby
wskazywał ten sam plik. *Zaznacz zerwane* zaznacza w panelu każde dowiązanie, które nigdzie nie wskazuje: te
oznaczone na liście znakiem `!`, gdy nie pokazuje ona ikon.

### Wszystkie nazwy pliku

Plik z dowiązaniami twardymi ma kilka nazw, być może w różnych katalogach. *Plik > Dowiązania > Pokaż twarde
dowiązania* znajduje wszystkie nazwy, jakie plik pod kursorem ma w swoim systemie plików, i wyświetla je w
panelu, tak jak [Znajdź plik](panels.md#wyszukiwanie-plików) wyświetla to, co znalazł; `Enter` na `..` wraca. Katalogi,
których nie wolno czytać, są pomijane, więc znalezionych nazw może być mniej, niż plik ma. Kolumna *Dowiązania*
widoku szczegółowego pokazuje, ile nazw ma plik.

## Dzielenie i łączenie

*Plik > Rozdziel/połącz* działa na pliku pod kursorem, a nazwa pliku decyduje, którą z dwóch czynności wykona.

### Dzielenie

Każdy zwykły plik jest dzielony na części o nazwach `NAME.001`, `NAME.002` itd. w podanym katalogu.

![Okno Podziel plik: gdzie trafiają części, rozmiar części i opcja pliku sumy kontrolnej](shots/split.svg)

- *Rozm. części* to rozmiar każdej części: liczba bajtów albo liczba, po której następuje `K`, `M` lub `G`, na
  przykład `100M` lub `1.44M`.
- *Zapisz plik sumy kontrolnej (.crc)* zapisuje także `NAME.crc`, który zawiera nazwę, rozmiar i sumę kontrolną
  pliku. Dzięki niemu można sprawdzić połączony plik.

Plik nie większy niż jedna część nie jest dzielony. Te części potrafią połączyć Total Commander, Double Commander
i 7-Zip.

### Łączenie

Na części (`NAME.001`) albo na pliku `NAME.crc` zestawu polecenie składa plik z powrotem w podanym katalogu.
Odczytuje części po kolei, aż zabraknie którejś. Z plikiem `.crc` sprawdza także wynik; jeśli suma kontrolna się
nie zgadza, plik zostaje zachowany, a użytkownik dostaje o tym informację.

## Kodowanie i dekodowanie UU

Kodowanie UU zamienia dowolny plik na zwykły tekst, który można wysłać tam, gdzie dozwolony jest tylko tekst.

### Kodowanie

`Ctrl+F7` koduje plik pod kursorem do `NAME.uue`. Duży plik jest zapisywany w sekcjach, każda w osobnym pliku.

![Okno Kodowanie UU: plik do zapisania, prefiksy, poziom sum kontrolnych, wiersze na sekcję i końce wierszy](shots/uu-encode.svg)

- *Prefiksy* dodają wiersze przed danymi: datę i czas pliku, użytą tablicę znaków i statystykę.
- *Sumy kontrolne* dodają sumy kontrolne, aby przy dekodowaniu można było wykryć uszkodzenia: brak, dla całego
  pliku, dla każdej sekcji, dla każdego wiersza albo sumę 64-bitową.
- *Wierszy na sekcję* to liczba wierszy danych w jednej sekcji.
- *Format pliku* wybiera, jak kończą się wiersze: jak w DOS-ie albo jak w systemie UNIX.

### Dekodowanie

`Ctrl+F8` dekoduje plik pod kursorem do podanego katalogu. Jeden plik może zawierać kilka zakodowanych plików i
ich sekcje w dowolnej kolejności.

- *Sprawdzaj istniejące pliki* pyta przed zastąpieniem pliku, który już istnieje.
- *Pokazuj błędy* wyświetla każdy błąd znaleziony w danych.
- *Zapisuj uszkodzone pliki* zapisuje plik nawet wtedy, gdy jego dane były uszkodzone.

## Sumy kontrolne

Lista sum kontrolnych zawiera skrót każdego pliku, dzięki czemu pliki można później sprawdzić pod kątem uszkodzeń
lub zmian.

![Okno Oblicz sumy kontrolne: pięć algorytmów, jedna lista lub lista dla każdego pliku oraz nazwa listy](shots/checksums.svg)

*Plik > Kodowanie > Sumy kontrolne > Oblicz* oblicza skróty zaznaczonych plików i wszystkiego wewnątrz
zaznaczonych katalogów.

- *Algorytm* to *MD5*, *SHA-1*, *SHA-256*, *SHA-512* lub *BLAKE2b*.
- *Jedna lista dla wszystkich* zapisuje jedną listę, nazwaną w wierszu *Plik listy*. *Osobna lista dla każdego
  pliku* zapisuje listę obok każdego pliku.

*Weryfikuj* odczytuje zaznaczone listy albo listę pod kursorem, ponownie oblicza skróty wymienionych w nich plików
i podaje, ile się zgadza. Pliki, które się nie zgadzają lub których brakuje, są wymienione w sekcji *Problemy*.

Są to te same listy, które zapisują i sprawdzają `md5sum`, `sha256sum` i ich krewni, więc każda ze stron może
weryfikować listy drugiej. Algorytm listy rozpoznaje się po jej nazwie, takiej jak `.sha256sum`, `.sha256` lub
`SHA256SUMS`, a w przeciwnym razie po długości skrótów.

## Szyfrowanie

*Plik > Kodowanie > Szyfrowanie* szyfruje i odszyfrowuje pliki za pomocą GnuPG (`gpg`) lub `age`. Program, który
nie jest zainstalowany, jest wyszarzony.

![Okno Szyfruj pliki: program, hasło lub klucze odbiorców i dwie opcje](shots/encryption.svg)

*Zaszyfruj* działa na zaznaczonych plikach i wszystkim wewnątrz zaznaczonych katalogów. Każdy plik jest
zapisywany obok siebie jako `NAME.gpg` lub `NAME.age`.

- *Program* to *GnuPG (gpg)* lub *age*.
- *Szyfruj dla*: *Hasło*, wpisywane dwukrotnie, albo *Klucze odbiorców*. Odbiorców rozdziela się spacjami:
  identyfikatory kluczy lub odciski dla gpg, klucze lub pliki kluczy dla age. *Klucze* wybiera spośród kluczy gpg.
- *ASCII armor* zapisuje zaszyfrowane pliki jako tekst; gpg nadaje im nazwy `NAME.asc`.
- *Usuń oryginały* usuwa każdy plik, gdy tylko zostanie zapisana jego zaszyfrowana kopia.

*Odszyfruj* działa na zaznaczonych zaszyfrowanych plikach albo na pliku pod kursorem i zapisuje każdy z powrotem
obok siebie pod nazwą bez końcówki. O hasło program pyta tylko wtedy, gdy plik go wymaga, i tylko raz dla
wszystkich.

## Konwersja tekstu

*Plik > Kodowanie > Konwertuj tekst* przepisuje zaznaczone pliki tekstowe albo plik pod kursorem w innym
kodowaniu lub z innymi końcami wierszy. Każdy plik jest zmieniany w miejscu.

![Okno Konwertuj pliki tekstowe: kodowanie do zapisu, sposób odczytu innych plików i końce wierszy](shots/convert-text.svg)

- *Kodowanie* to kodowanie, w którym pliki są zapisywane.
- *Czytaj nie-UTF-8 jako* to kodowanie przyjmowane dla pliku, który nie jest w UTF-8 i nie ma znacznika kolejności
  bajtów. Gdy nic nie jest wybrane, taki plik zostaje pominięty.
- *Końce wierszy*: *Bez zmian*, *LF (Unix)*, *CRLF (DOS, Windows)* lub *CR (klasyczny Mac)*.
- *Zachowaj czasy plików* nadaje każdemu przepisanemu plikowi czas, jaki miał wcześniej.

Plik, który wygląda na binarny, plik, którego tekstu wybrane kodowanie nie potrafi zapisać, i bardzo duży plik
zostają pominięte, a program podaje powód. Plik, który wyszedłby bez zmian, nie jest zapisywany.

## Otwieranie programem

*Plik > Otwórz programem* otwiera plik pod kursorem w jednej z aplikacji pulpitu, wybranej z listy tych, które
obsługują jego typ; zwykle używana jest pierwsza.

- *Inne aplikacje* wymienia wszystkie pozostałe zainstalowane aplikacje.
- *Ustaw domyślną* wybiera aplikację, w której ten typ będzie odtąd otwierany, i niczego nie otwiera.
- *Polecenie* pyta o własny wiersz polecenia. `!.!` oznacza w nim plik; bez tego nazwa pliku jest dopisywana na
  końcu. Polecenie działa w konsoli, a każde rozszerzenie ma własną historię użytych poleceń.

Wymaga to programu `gio` pulpitu albo narzędzi KDE; zob. *Integracja z pulpitem* na stronie
[Komunikacja](settings.md#komunikacja) ustawień. Plik na serwerze jest najpierw pobierany. To, co zmieni
aplikacja, nie jest odsyłane z powrotem; to, co zmieni *Polecenie*, jest odsyłane, gdy polecenie się zakończy.

`Enter` na pliku, którego nie obsługuje żaden wpis w `extensions.ini`, także otwiera go w aplikacji pulpitu, o
ile na stronie [Panele plików](settings.md#panele-plików) zaznaczone jest pole *Wysyłaj inne pliki do pulpitu*.

## Drukowanie

`Ctrl+F9` albo *Plik > Drukuj* drukuje wybrane pliki po zadaniu pytania. Trafiają one do drukarki systemowej
przez `lp`, a tam, gdzie nie ma `lp`, przez `lpr`, które drukują na `$PRINTER` lub na drukarce domyślnej. Katalogi
są pomijane, a każdy plik zostaje odznaczony, gdy tylko trafi do drukarki. Edytor drukuje swój tekst klawiszem
`F8`.
