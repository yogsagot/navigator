# Wtyczki

Wtyczka to kod napisany przez kogoś innego niż autorzy Navigatora, który Navigator wczytuje przy starcie. Wtyczka może
dodawać polecenia, pozycje menu, okna, ustawienia, kolumny paneli, połączenia i formaty archiwów albo odmówić
wykonania operacji (wtyczka może na przykład nie pozwolić na usunięcie pewnych plików). Wtyczki nie są częścią DOS
Navigatora, który nie miał żadnych.

**Wtyczka działa z twoimi uprawnieniami**: może odczytać i zmienić wszystko, co ty możesz. Instaluj wtyczki z
katalogu, którego wtyczki ktoś przeczytał, albo od ludzi, którym ufasz.

Każda zmiana wtyczek zaczyna obowiązywać przy następnym uruchomieniu Navigatora. Navigator nigdy nie wczytuje ani nie
wyładowuje wtyczki w trakcie działania.

## Gdzie wtyczki dodają coś do menu

Wtyczki nie wydłużają menu Navigatora. Gra jest w `≡ > Gry`, które zajmuje miejsce pozycji *Gra*, gdy tylko
zainstalowana jest wtyczka z grą, a gra samego Navigatora jest pierwsza. To, co wtyczka dodaje do innego menu, jest w
podmenu *Wtyczki* tego menu (`Narzędzia > Wtyczki`, `Dysk > Wtyczki`), tak jak to, co dodaje do menu prawego
przycisku, jest w podmenu *Wtyczki* tamtego menu. Każde z nich pojawia się tylko wtedy, gdy jakaś wtyczka coś w nim
umieściła.

Funkcja, która była częścią Navigatora, zanim stała się jedną z [własnych wtyczek Navigatora](#własne-wtyczki-navigatora), zachowuje swoje
dawne miejsce: *Plik > Projekty*, *Plik > Kodowanie > Szyfrowanie*, *Edytor > Opcje > Podgląd obok*, *Edytor > Serwer języka*, *Dysk > Rozmiary katalogów* oraz pozycje
*Narzędzia > Połączenie* i *Narzędzia > Zdalna powłoka*.

## Własne wtyczki Navigatora

Te wtyczki również piszą autorzy Navigatora, ale nie wchodzą one w skład pakietów Navigatora: zainstaluj wtyczkę z
[katalogu](#katalog) albo poleceniem `nav plugin install ID`. Po instalacji jej podręcznik pojawia się w sekcji
*Wtyczki* na końcu spisu treści Pomocy.

| Wtyczka | Co dodaje |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Serwery FTP i FTPS, udziały Windows i Samby, Amazon S3 i zgodne magazyny oraz każde zdalne miejsce, które zna rclone |
| `containers`, `k8s` | Kontenery Dockera i Podmana, urządzenia z Androidem przez adb, pody Kubernetesa |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument i inne pokazywane przez `F3` jako strona |
| `encryption` | *Plik > Kodowanie > Szyfrowanie*, za pomocą GnuPG lub age |
| `dirsizes` | *Dysk > Rozmiary katalogów*: co zajmuje miejsce w katalogu |
| `preview` | *Edytor > Opcje > Podgląd obok*: Pokaż tekst Markdown lub HTML wyrenderowany obok niego |
| `lsp` | *Edytor > Serwer języka*: Otwórz tekst na serwerze języka, który wskazuje dla niego lsp.ini |
| `api` | *Narzędzia > Wtyczki > Klient API*: żądania HTTP wysyłane i przechowywane tak jak w Bruno, ze środowiskami i historią; import z Postmana, OpenAPI i cURL |
| `irc` | *Narzędzia > Wtyczki > Klient IRC*: IRC tak, jak mówi nim mIRC, karta dla każdego kanału i rozmowy prywatnej, z dziennikami i przesyłaniem plików przez DCC |
| `projects` | *Plik > Projekty*: drzewo folderu obok edytora, jego pliki w kartach |
| `processes`, `services` | Lista procesów i monitor systemu; usługi systemu |
| `git`, `vcs` | Historia, commity i gałęzie gita; litery stanu dla gita, Mercuriala, Subversion i Jujutsu |

Pozostałe wymienia katalog: kopie zapasowe, migawki, sejfy, tagi, zdjęcia, muzyka, narzędzia PDF, odtwarzacz muzyki,
zadania crona, udostępnianie przez WWW, asystent i gry.

## Okno Wtyczki

`Opcje > Wtyczki` wymienia każdą wtyczkę z jej wersją i stanem:

| Stan | Co oznacza |
|---|---|
| Działające | Wczytana i działa |
| Wył. | Wyłączona; Navigator jej nie wczytuje |
| Błąd | Zgłosiła błąd podczas wczytywania lub uruchamiania i została pominięta. Wiersze pod listą najpierw mówią dlaczego; [`Dlaczego`](#gdy-wtyczka-zawiedzie) pokazuje cały raport |
| Nie dla tego Navigatora | Została napisana dla innej wersji Navigatora lub jego interfejsu wtyczek i nie jest wczytywana |
| Włączona po restarcie, Wyłączona po restarcie, Usunięta po restarcie, *wersja* po restarcie | Zmiana, która czeka na ponowne uruchomienie Navigatora |

Wiersze pod listą dotyczą wtyczki pod kursorem: dlaczego zawiodła lub jest pomijana, jeśli tak jest, potem jej opis,
kategoria i tagi, a potem, skąd pochodzi: zainstalowana przez Navigatora, zainstalowana przez pip albo katalog w
`plugins/` obok `navigator.ini`.

| Przycisk | Co robi |
|---|---|
| Włącz, Wyłącz | Włącza lub wyłącza wtyczkę od następnego uruchomienia. Zapisuje to w `navigator.ini`, w sekcji `[plugins]` |
| Usuń | Usuwa wtyczkę zainstalowaną przez Navigatora i pyta, czy usunąć też jej ustawienia, jej tabele w bazie danych i jej pliki. Wtyczkę zainstalowaną przez pip usuwa się przez pip; tę w `plugins/` przez usunięcie jej katalogu |
| Zainstaluj | Instaluje wtyczkę z pliku lub spod adresu (zob. niżej) |
| Katalog | Otwiera [katalog](#katalog) |
| Ustawienia | Otwiera stronę wtyczki w `Opcje > Ustawienia`, dla działającej wtyczki, która ją ma |
| Dlaczego | Dla wtyczki, która zawiodła lub jest pomijana: [dlaczego](#gdy-wtyczka-zawiedzie), w całości |
| Restartuj | Uruchamia Navigatora ponownie, zachowując okna na pulpicie, by zmiany zaczęły obowiązywać. Pyta o niezapisane teksty i pracę w tle tak jak przy wyjściu |
| Zamknij | Zamyka okno. To, co zrobiły przyciski, zostaje zachowane |

## Gdy wtyczka zawiedzie

`Dlaczego` otwiera okno z powodem, dla którego wtyczka zawiodła, a pod nim raport, który Navigator zapisał w
`errors.log` (obok swojej bazy danych), gdy wtyczka zgłosiła błąd podczas importu, rejestracji lub uruchamiania: błąd
i wiersze kodu, z których pochodził, a ostatni wiersz to sam błąd. `Kopiuj` umieszcza powód i raport w schowku, by
wysłać je temu, kto opiekuje się wtyczką. Wtyczka pominięta, zanim wykonał się jakikolwiek jej kod (nie dało się
odczytać jej `plugin.toml` albo jest dla innego Navigatora), nie ma raportu: powód to wszystko, co jest.

Częste powody:

| Powód | Co zrobić |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Wtyczka potrzebuje biblioteki, która nie jest zainstalowana. Zainstaluj ją ponownie z katalogu, który instaluje to, czego potrzebuje, albo zainstaluj bibliotekę |
| `... is not an installed package` | Punkt wejścia wskazuje pakiet, którego Python nie może znaleźć: wtyczka usunięta przez pip, ale nie do końca. Zainstaluj ją ponownie albo usuń przez pip |
| `... has the id` | Dwie wtyczki mają ten sam identyfikator; wczytywana jest pierwsza znaleziona, a druga pomijana |

## Katalog

`Katalog` odczytuje indeks wtyczek, listę wtyczek przeczytanych przez opiekunów Navigatora, i pokazuje je w siatce
tak dużej, jak pozwala ekran. Pisz w `Szukaj` (albo po prostu w siatce), by zostawić wtyczki, które mają każde wpisane
słowo w nazwie, opisie lub tagach. `Kategoria` zostawia te jednego rodzaju: pliki i dyski, przeglądarki i dokumenty,
programowanie, system, multimedia, produktywność, AI, gry lub wszystkie. Każdy wiersz pokazuje:

| Kolumna | Co pokazuje |
|---|---|
| Stan | *Zainstalowana*, *Aktualizacja* (wyszło wydanie nowsze niż twoje), *Niedostępna* (żadne wydanie nie pasuje do tego Navigatora, Pythona lub komputera) albo nic: niezainstalowana |
| Wtyczka, Nazwa | Identyfikator wtyczki i jej nazwa |
| Kategoria | Jakiego rodzaju to wtyczka (na dość szerokim ekranie; inaczej jest pokazywana pod siatką) |
| Najnowsza | Jej najnowsze wydanie pasujące do tego Navigatora, Pythona i komputera |
| Zainstalowana | Wersja, którą masz, jeśli jakąś masz |
| Opis | Co robi (na dość szerokim ekranie; inaczej jest pokazywany pod siatką) |

Zainstalowane wtyczki są rysowane kolorem wyróżnienia listy, aktualizacje pogrubione, a niedostępne blado. Kliknij
tytuł kolumny, by po niej sortować, i jeszcze raz, by odwrócić kolejność. Wiersz nad siatką liczy wymienione wtyczki,
ile jest zainstalowanych i ile ma aktualizację. Pod siatką jest opis wtyczki pod kursorem, jej kategoria i tagi oraz
to, co z niej jest zainstalowane.

Przycisk obok mówi, co zrobi: `Zainstaluj` instaluje najnowsze pasujące wydanie, `Aktualizuj` zastępuje nim twoją
wersję, a gdy masz najnowszą, ma napis `Zainstalowana` (i nic nie robi). Dwukrotne kliknięcie wiersza albo Enter na
nim robi to samo. Katalog zostaje otwarty, a jego wiersz zmienia się na *Zainstalowana*, więc możesz przejść do
następnej wtyczki. `Aktualizuj wszystkie`, na górze, aktualizuje każdą wtyczkę, która ma aktualizację, jedną po
drugiej pod paskiem postępu; `Anuluj` zatrzymuje się, gdy instalowana wtyczka zostanie ukończona, a wtyczka, która
zawiedzie, jest podawana na końcu, podczas gdy pozostałe i tak są aktualizowane. To, co zainstalowano, działa od
następnego uruchomienia Navigatora: zamknięcie katalogu wraca do okna Wtyczki, gdzie robi to `Restartuj`.

Każda wtyczka i każda potrzebna jej biblioteka jest pobierana i sprawdzana z sumą kontrolną podaną w indeksie; plik,
który się różni, zostaje odrzucony. Indeks jest podpisany, a Navigator sprawdza podpis, gdy zainstalowany jest
`gpg`. Gdy wiersz na dole katalogu mówi, że indeks nie jest zweryfikowany, Navigator nie mógł go sprawdzić i polega na
bezpiecznym połączeniu i sumach kontrolnych.

## Instalacja z pliku

`Zainstaluj` prosi o wheel wtyczki (plik `.whl`), `.zip` jej pakietu albo adres `https://` jednego z nich. Nikt nie
sprawdził wtyczki zainstalowanej w ten sposób, więc Navigator pyta przed jej instalacją.

## Z wiersza poleceń

Polecenie `nav plugin` robi to samo bez otwierania Navigatora:

```
nav plugin list                    każda wtyczka i jej stan
nav plugin search WORDS            wtyczki z katalogu z tymi słowami (--category ID: jednego rodzaju)
nav plugin install NAME            wtyczka z katalogu (NAME==VERSION dla jednego wydania)
nav plugin install FILE.whl        wtyczka z pliku lub spod adresu https://, po pytaniu
nav plugin update                  nowsze wydania tego, co zainstalował katalog
nav plugin disable NAME            i enable
nav plugin remove NAME             --purge usuwa też jej ustawienia, tabele i pliki
nav plugin info NAME               co wtyczka mówi o sobie i gdzie się znajduje
```

`nav --no-plugins` uruchamia Navigatora bez żadnej wtyczki, co pomaga, gdy wtyczka nie pozwala Navigatorowi działać.

## Gdzie przechowywane są wtyczki

Navigator przechowuje instalowane przez siebie wtyczki w `~/.local/share/navigator/plugins/` (w `$XDG_DATA_HOME`, gdy
jest ustawiona), a własne pliki wtyczki w `~/.local/share/navigator/plugin-data/`. Navigator nie wczytuje żadnej
wtyczki z katalogu, który może zmienić inny użytkownik. Strony pomocy wtyczki są wymienione na stronie spisu treści tej
pomocy, w sekcji *Wtyczki*.
