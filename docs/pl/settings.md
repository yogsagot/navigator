# Ustawienia

*Opcje > Ustawienia* zawiera wszystkie ustawienia na piętnastu stronach. `Ctrl+PgUp` i `Ctrl+PgDn` zmieniają
strony; pozycje w *Opcje > Konfiguracja* i *Opcje > Menedżer plików* otwierają okno od razu na swojej stronie.
Zatrzymanie wskaźnika myszy na opcji pokazuje, co ona robi.

*OK* od razu stosuje zmiany i zapisuje je w `navigator.ini`. *Anuluj* je odrzuca.

![Okno Ustawienia na stronie Potwierdzenia, z kartami stron u góry](shots/settings.svg)

## System

![Okno Ustawienia na stronie System: opcje, katalog tymczasowy, co zrobić przy nieoczekiwanym błędzie, raport o zawieszeniu i dostęp root](shots/settings-system.svg)

- *Wbudowany edytor* i *Wbudowany podgląd*: `F4` i `F3` używają własnego edytora i podglądu Navigatora. Gdy są
  wyłączone, uruchamiają program wskazany w `$EDITOR` i `$PAGER`.
- *Schowek systemowy*: kopiowanie do schowka pulpitu i wklejanie z niego. Gdy jest wyłączone, Navigator prowadzi
  własny schowek.
- *Pokaż ukryte pliki*: nowy panel pokazuje pliki ukryte. `Ctrl+H` przełącza jeden panel.
- *Sync po kopiowaniu*: każdy skopiowany plik jest zapisywany na dysk, zanim zostanie uznany za gotowy.
- *Wbudowany terminal*: `Ctrl+O` pokazuje konsolę wewnątrz Navigatora. Gdy jest wyłączone, cały terminal zostaje
  oddany powłoce.
- *Okna poleceń powiększone* i *Okna poleceń modalne*: jak otwiera się polecenie uruchamiane we własnym oknie.
- *Katalog tymczasowy*: gdzie trafiają pliki tymczasowe. Puste oznacza `$TMPDIR`.
- *Nieoczekiwane błędy*: nieoczekiwany błąd albo pokazuje komunikat ze szczegółami, albo zamyka Navigatora i
  wypisuje je.
- *Raportuj zawieszenie po*: przez ile sekund Navigator może nie odpowiadać, zanim przyczyna zostanie zapisana w
  `errors.log`.
- *Dostęp root*: jak krok, któremu odmówiono uprawnień, można wykonać ponownie jako root: przez `sudo`, przez
  `pkexec` albo wcale.
- *Trzymaj root przez*: ile minut dostęp root pozostaje otwarty po ostatnim użyciu. Zobacz
  [Praca jako root](as-root.md).

## Start

![Okno Ustawienia na stronie Start: opcje uruchamiania i zamykania](shots/settings-startup.svg)

- *Uruchom menu użytkownika*: menu użytkownika (`F2`) otwiera się przy starcie Navigatora.
- *Wyczyść historię*: wpisy historii, które nie są przypięte, są usuwane przy każdym starcie.
- *Wyjście po godzinie bezczynności*: Navigator kończy pracę po godzinie bez naciśnięcia klawisza i kliknięcia.
- *Autozapis pulpitu*: okna są zapisywane przy wyjściu i przywracane przy następnym starcie.
- *Zachowaj katalog*: aktywny panel zachowuje swój katalog po poleceniu oraz w przywróconym pulpicie.

## Interfejs

![Okno Ustawienia na stronie Interfejs: opcje ekranu, rozmiar historii i zwłoka podpowiedzi oraz język, kolory, glify, znaczniki, kierunek, karty i okna na pasku](shots/settings-interface.svg)

- *Zegar*, *Ukryj menu*, *Ukryj pasek stanu*: zegar na pasku menu, sam pasek menu aż do `F10` oraz pasek klawiszy
  w dolnym wierszu.
- *ESC - ekran użytkownika*: `Esc` przy pustym wierszu poleceń pokazuje konsolę do następnego klawisza.
- *Ukryj wiersz poleceń* i *Autoukrywanie wiersza poleceń*: ukrywa wiersz poleceń zawsze albo wtedy, gdy jest
  pusty.
- *Kursor blokowy*: kursor blokowy w wierszu poleceń.
- *Pozycja edytora* i *Pozycja podglądu*: plik otwiera się ponownie w tym oknie i w tym miejscu, w którym go
  zostawiono.
- *Historia edycji*, *Historia podglądu*, *Historia katalogów*: prowadzi listy, które pokazują `Alt+PgUp`,
  `Alt+PgDn` i `Alt+Backspace`.
- *Rozm. historii*: ile wpisów przechowuje każda lista historii.
- *Zwłoka podp. (ms)*: jak długo wskaźnik myszy musi spoczywać, zanim pojawi się podpowiedź; 0 wyłącza
  podpowiedzi.
- *Język*: język napisów i komunikatów.
- *Kolory*: ile kolorów wysyłać do terminala.
- *Glify*: jakie znaki ma według założenia czcionka terminala: zwykłe ASCII, Unicode albo ikony Nerd Font.
- *Przyciemniaj tło okien*: to, co jest za oknem dialogowym, jest rysowane bladziej.
- *Znaczniki*: jak rysowane są pola wyboru i przyciski opcji.
- *Kierunek tekstu*: od lewej do prawej, od prawej do lewej albo tak, jak czyta się dany język.
- *Położenie kart*: gdzie to okno pokazuje swoje karty.
- *Okna na pasku*: czy otwarte okna są wymieniane na pasku menu, według numerów czy z tytułami.

## Potwierdzenia

Każde pole sprawia, że Navigator pyta przed działaniem: usunięciem jednego pliku, usunięciem kilku, usunięciem
niepustego katalogu, usunięciem plików tylko do odczytu, utworzeniem katalogu wskazanego przez kopiowanie,
przeciągnięciem i upuszczeniem, wyjściem, zapisem w edytorze, usunięciem zakładki oraz zamknięciem okna polecenia,
którego polecenie wciąż działa.

## Wygaszacze

![Okno Ustawienia na stronie Wygaszacze: wybrane i dostępne wygaszacze ekranu oraz czas, po którym któryś się uruchamia](shots/settings-savers.svg)

Wygaszacz ekranu przejmuje ekran po pewnym czasie bez naciśnięcia klawisza i kliknięcia.

- *Wybrane* wygaszacze działają na zmianę. *Dodaj* przenosi jeden z listy *Dostępne*, a *Usuń* go z niej usuwa.
- *Czas* to czas oczekiwania albo *Nigdy*.
- *Mysz wywołuje wygaszacz*: przesunięcie wskaźnika w prawy górny róg od razu uruchamia wygaszacz; dopóki
  wskaźnik jest w prawym dolnym rogu, żaden się nie uruchamia.

## Kraj

![Okno Ustawienia na stronie Kraj: format daty, czas, pierwszy dzień tygodnia, kalendarz i przykład](shots/settings-country.svg)

- *Format daty*: kolejność, w jakiej zapisywane są daty, albo *Własny*, z formatem wpisanym w wierszu *Własny
  format*.
- *Czas*: zegar 12-godzinny albo 24-godzinny.
- *Tydzień od*: pierwszy dzień tygodnia w kalendarzach.
- *System kalendarza* i *Widok kalendarza*: który kalendarz pokazuje okno Kalendarz i czy stoi obok
  gregoriańskiego.

*Przykład* pokazuje datę i godzinę zapisane w wybrany sposób.

## Edytor/podgląd

![Okno Ustawienia na stronie Edytor/podgląd: opcje edytora, opcje podglądu, marginesy, rozmiar tabulacji, znak nowego wiersza i kodowanie awaryjne](shots/settings-editor-viewer.svg)

Z czym startuje nowe okno edytora lub podglądu. Większość opcji edytora można przełączyć dla jednego okna w jego
menu *Opcje*.

Opcje edytora:

- *Kopie zapasowe*: zapis klawiszem `F2` zachowuje stary plik jako `NAME.bak`.
- *Backspace cofa wcięcie*: `Backspace` w początkowych odstępach cofa do wcięcia wiersza powyżej.
- *Autonawiasy*: wpisanie `(`, `{` lub `[` wpisuje też jego parę.
- *Autowcięcie*: `Enter` wcina nowy wiersz tak jak wiersz powyżej.
- *Autozawijanie* i *Justuj przy zawijaniu*: wiersz wpisany za prawy margines jest zawijany, a pozostawiony
  wiersz jest rozciągany do marginesu.
- *Bloki pionowe*: bloki są zaznaczane jako kolumny.
- *Optymalne wypełnienie*: odstępy sięgające pozycji tabulacji są zapisywane jako tabulacja.
- *Podświetl wiersz* i *Podświetl kolumnę*: wiersz i kolumna kursora są podświetlone.
- *Trwałe bloki*: blok pozostaje zaznaczony, gdy kursor się przesuwa. *Nadpisuj bloki*, gdy tamto jest
  wyłączone: pisanie i wklejanie zastępują blok.
- *Zablokuj plik*: edytor utrzymuje na swoim pliku blokadę, którą widzą inne programy.
- *Tab wstawia tabulację*: `Tab` wstawia znak tabulacji, a nie spacje.
- *Numery wierszy*: wiersze są numerowane po lewej stronie.
- *Serwer języka*: nowy edytor otwiera swój tekst w [serwerze języka](editor.md#serwery-języka), którego
  `lsp.ini` wskazuje dla niego. Domyślnie wyłączone, ponieważ uruchamia program.
- *Pasek opcji*: dolna ramka pokazuje opcje okna, a kliknięcie przełącza jedną z nich.

Opcje podglądu: *Tryb hex* otwiera pliki w trybie szesnastkowym, *Łamanie wierszy* zawija długie wiersze, a
*Pasek flag* działa jak pasek opcji edytora.

- *Lewy margines*, *Prawy margines*, *Akapit*: marginesy do [formatowania akapitów](editor.md#marginesy).
- *Tabulacja*: szerokość tabulacji.
- *Znak nowego wiersza*: zakończenie wiersza, jakie dostaje nowy plik.
- *Kodowanie awaryjne*: jako co edytor czyta plik, który nie jest w UTF-8.

## Typy podglądu

![Okno Ustawienia na stronie Typy podglądu: każdy rodzaj pliku, który F3 pokazuje w szczególny sposób, z polem do włączania i maskami plików](shots/settings-viewer-types.svg)

Które pliki `F3` pokazuje inaczej niż jako tekst: Markdown, reStructuredText i HTML jako stronę, PDF jako jego
tekst, obrazy jako obrazy, CSV i TSV jako tabelę, a pliki strukturalne (JSON, YAML, TOML, XML) jako drzewo. Każdy
rodzaj ma pole, które go włącza, i wiersz [masek plików](panels.md#maski-plików) mówiący, do których plików się
stosuje. *Bazy SQLite* to maska plików, które mają być otwierane jako baza danych.

## Panele plików

![Okno Ustawienia na stronie Panele plików: zachowanie paneli i opcje wyświetlania, prawy przycisk i zapamiętywanie ustawień katalogów](shots/settings-file-manager.svg)

Zachowanie:

- *Autozmiana katalogu*: panel podąża za kursorem w drzewie obok.
- *Przeciągnij-i-upuść z kolumn*: pliki można wyciągać z panelu myszą.
- *Dźwięk po kopiowaniu*: dzwonek terminala rozbrzmiewa po zakończeniu kopiowania.
- *ENTER otwiera archiwa*: `Enter` na archiwum wchodzi do niego jak do katalogu.
- *ENTER montuje obrazy*: `Enter` na pliku `.iso` lub `.img` montuje go i otwiera.
- *SPACJA zaznacza*, *DEL usuwa pliki*, *BS - do katalogu nadrzędnego*: te klawisze działają w panelu, gdy wiersz
  poleceń jest pusty.
- *Klawisze ←/→*: strzałki, `Home` i `End` edytują wiersz poleceń, w którym jest tekst. Gdy jest wyłączone,
  robią to razem z `Shift`.
- *Autoodświeżanie paneli*: panel ponownie odczytuje swój katalog, gdy ten zmieni się na dysku.
- *F8 przenosi do Kosza*: `F8` przenosi pliki do Kosza zamiast je usuwać.
- *Wysyłaj inne pliki do pulpitu*: `Enter` na pliku, dla którego nie ustawiono programu, otwiera go w aplikacji
  pulpitu.
- *Wracaj do pozycji kursora*: po powrocie do katalogu kursor staje tam, gdzie go zostawiono.
- *Szer. kolumny Millera*: szerokość kolumny w widoku Millera.

Wyświetlanie:

- *Tytuły kolumn*: wiersz nagłówka nad kolumnami.
- *Rozdzielacz info*: linia nad podsumowaniem pod listą.
- *Znak zaznaczenia* i *Znak*: zaznaczony plik jest oznaczany znakiem, oraz jakim.
- *Wiersz celu dowiązania*: wiersz pod panelem pokazuje, dokąd wskazuje dowiązanie symboliczne.
- *Flagi opcji*: dolna ramka pokazuje opcje panelu, a kliknięcie przełącza jedną z nich.
- *Stan git*: w drzewie roboczym gita stan każdego pliku, a gałąź w tytule.

*Prawy przycisk* wybiera, co robi prawy przycisk myszy w panelu: otwiera menu kontekstowe albo zaznacza pliki.
*Zapamiętaj ustawienia katalogu* wybiera, które katalogi zachowują własną kolejność sortowania, widok, kolumny i
maskę plików.

## Panel info

![Okno Ustawienia na stronie Panel info: wiersze pokazywane przez panel informacyjny, wszystkie zaznaczone](shots/settings-drive-info.svg)

Które wiersze pokazuje panel informacyjny (`Ctrl+L`): nazwę katalogu, jego podsumowanie, plik pod kursorem,
szczegóły multimediów, rozmiar woluminu, wolne miejsce i etykietę, pamięć komputera oraz plik informacyjny
katalogu.

## Domyślne panele

![Okno Ustawienia na stronie Domyślne panele: kolejność sortowania, wiersze pod listą, lewy panel i tryb panelu](shots/settings-panel-defaults.svg)

Jak startują panele nowego menedżera plików.

- *Sortuj wg* i *Odwrotna kolejność*: kolejność, w jakiej wymieniane są pliki.
- *Rozmiar katalogów*: rozmiar każdego katalogu jest liczony i pokazywany.
- *Bieżący plik*, *Zaznaczone pliki*, *Podsumowanie*, *Wolne miejsce*: wiersze pod listą.
- *Kolorowanie grup*: pliki są kolorowane według typu.
- *Pierwsze wykonywalne* i *Pierwsze archiwa*: te pliki są wymieniane przed pozostałymi.
- *Lewy panel w nowym Menedżerze*: panel plików, panel informacyjny, drzewo albo nic.
- *Tryb panelu*: widok prosty, szczegółowy albo lista.

## Kolumny

![Okno Ustawienia na stronie Kolumny: kolumny dla dysku, dla wyszukiwania plików i dla archiwum](shots/settings-column-defaults.svg)

Które kolumny panel pokazuje w widoku szczegółowym, osobno dla trzech rodzajów listy. `Alt+K` zmienia je dla
jednego panelu; zobacz [Ustawienia kolumn](panels.md#ustawienia-kolumn).

- *Dysk*: katalog na dysku lub na serwerze. Kolumny to *Rozmiar*, *Atrybuty*, *Dowiązania* (ile nazw ma plik),
  *Właściciel* i *Data*.
- *Szukanie*: lista, którą [Znajdź plik](panels.md#wyszukiwanie-plików) wypełnia panel. Te same kolumny.
- *Archiwa*: wnętrze archiwum. *Rozmiar oryginalny*, *Rozmiar spakowany*, *Stopień* (jak bardzo zostało
  spakowane), *Atrybuty*, *Właściciel* i *Data*.

## Podświetlanie

![Okno Ustawienia na stronie Podświetlanie: maski plików pięciu grup kolorowanych przez panele](shots/settings-highlight-groups.svg)

[Maski plików](panels.md#maski-plików) pięciu grup, które kolorują panele: *Obrazy*, *Audio i wideo*, *Dokumenty*,
*Kod źródłowy* i *Pliki tymczasowe*. Plik pasujący do maski grupy jest wyświetlany w kolorze tej grupy, dopóki w
panelu zaznaczone jest *Kolorowanie grup*. Same kolory należą do motywu i zmienia się je w *Opcje > Kolory*
([Kolory](customizing.md#kolory)).

Te grupy kolorują nazwy w panelach; jakie kolory dostaje tekst wewnątrz pliku w podglądzie i edytorze, ustawia się
w `highlight.ini` ([Podświetlanie składni](editor.md#podświetlanie-składni)).

## Komunikacja

![Okno Ustawienia na stronie Komunikacja: czasy połączeń, pobrane pliki, integracja z pulpitem, opcje ssh i powiadomienia](shots/settings-remote.svg)

- *Utrzymuj połączenie co*: jak często wysyłany jest komunikat utrzymujący otwarte połączenie z serwerem.
- *Oczekiwanie połączenia*: jak długo czekać na odpowiedź serwera.
- *Zamknij bezczynne po*: jak długo nieużywane połączenie pozostaje otwarte.
- *Sprawdzaj zmiany co*: jak często katalog na serwerze jest sprawdzany pod kątem zmian.
- *Plik zmieniony programem wraca*: czy taki plik jest wysyłany z powrotem: po zapytaniu, zawsze czy nigdy.
- *Integracja z pulpitem*: usługi którego pulpitu są używane do woluminów, połączeń i otwierania plików.
- *Opcje ssh zdalnej powłoki*: słowa dodawane do polecenia `ssh` każdej zdalnej powłoki.
- *Powiadamiaj o końcu długiej operacji bez nadzoru*: jak pulpit jest powiadamiany, że długa operacja się
  zakończyła, gdy terminal był w tle.

## Narzędzia

![Okno Ustawienia na stronie Narzędzia: pliki tożsamości age oraz jak często odświeżają się lista procesów, usługi i monitor systemu](shots/settings-tools.svg)

- *Pliki tożsamości age*: pliki kluczy, którymi `age` odszyfrowuje.
- *Lista procesów odświeżana co*, *Usługi odświeżane co*, *Monitor systemu odświeżany co*: jak często te okna się
  odświeżają.
- *Menedżer usług*: z którym menedżerem usług rozmawia okno Usługi.
- *Wiersze dziennika w F3*: jaką część dziennika usługi otwiera `F3`.
