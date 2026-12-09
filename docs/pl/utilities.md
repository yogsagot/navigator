# Narzędzia

## Lista procesów

*Narzędzia > Lista procesów* pokazuje działające procesy.

![Okno Lista procesów: osiem procesów z użytkownikiem, stanem, udziałem w CPU, pamięcią i poleceniem](shots/process-list.svg)

| Klawisz | Działanie |
|---|---|
| Pisanie, `F4` | Zawężenie listy do procesów, których polecenie, nazwa, użytkownik lub numer zawiera tekst; `Esc` czyści filtr |
| `Ctrl+T` | Pokazanie procesów jako drzewa rodziców i potomków |
| `Ctrl+H` | Pokazanie tylko własnych procesów |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sortowanie według numeru, użytkownika, stanu, obciążenia CPU, pamięci, polecenia |
| `Left`, `Right` | Przewijanie długich poleceń |
| `F3` | Pokazanie szczegółów procesu |
| `F7` | Wysłanie wybranego sygnału |
| `F8`, `Del` | Zakończenie procesu, po pytaniu |
| `Ctrl+R` | Ponowne odczytanie listy |

Kliknięcie tytułu kolumny sortuje według niej. Gdy wysłanie sygnału zostanie odrzucone z braku uprawnień,
Navigator proponuje wysłanie go jako root.

## Usługi

*Narzędzia > Usługi* wyświetla usługi systemu i steruje nimi przez systemd, OpenRC, runit lub SysVinit.

![Okno Usługi: siedem jednostek z ich stanem i informacją, czy uruchamiają się przy starcie systemu](shots/services.svg)

| Klawisz | Działanie |
|---|---|
| `Enter` | Pokazanie szczegółów usługi |
| `F3` | Pokazanie jej dziennika i śledzenie go |
| `F4` | Edycja jej konfiguracji |
| `F5`, `F6`, `F7` | Uruchomienie, ponowne uruchomienie, przeładowanie |
| `F8`, `Del` | Zatrzymanie, po pytaniu |
| `Ctrl+E`, `Ctrl+D` | Włączenie i wyłączenie uruchamiania przy starcie systemu |
| `Ctrl+U` | Pokazanie własnych usług użytkownika |
| `Ctrl+A` | Pokazanie jednostek wszystkich typów |
| `Ctrl+S` | Filtrowanie listy |
| `Ctrl+R` | Ponowne odczytanie listy |

Zmiana usługi systemowej zwykle wymaga uprawnień roota, które Navigator proponuje.

## Monitor systemu

*Narzędzia > Monitor systemu* pokazuje obciążenie każdego procesora, używaną pamięć i przestrzeń wymiany oraz
temperatury i prędkości wentylatorów zgłaszane przez komputer.

![Okno Monitor systemu: pasek dla każdego procesora, pamięci i przestrzeni wymiany oraz dwie temperatury](shots/system-monitor.svg)

## Edycja środowiska

*Narzędzia > Edytuj środowisko* pokazuje zmienne środowiskowe przekazywane programom uruchamianym z Navigatora i
pozwala je zmieniać.

![Edytor zmiennych środowiskowych: zmienne na liście i wartość tej pod kursorem](shots/environment.svg)

- *Zmienne* wyświetla nazwy. Wartość zmiennej pod kursorem jest w polu *Wartość*, gdzie można ją edytować.
- *Przemianuj* nadaje zmiennej inną nazwę.
- *Dołącz* dodaje nową zmienną.
- *Usuń* usuwa zmienną pod kursorem.
- *OK* zachowuje zmiany; *Anuluj* odrzuca je wszystkie.

Zmiany docierają do programów, które Navigator uruchamia od tej chwili: zewnętrznego podglądu i edytora, poleceń
menu użytkownika i powłoki w konsoli. Obowiązują do wyjścia z Navigatora.

## Informacje o systemie

*Narzędzia > Informacje o systemie* pokazuje, czym jest komputer: *Płyta główna* i procesor, *Dyski*, *Pamięć*,
a w części *Inne* system, jego jądro, nazwa hosta i czas od uruchomienia.

![Okno Informacje o systemie: płyta główna, dyski, pamięć i system](shots/system-information.svg)

## Kalendarz

*Narzędzia > Kalendarz* pokazuje miesiąc z zaznaczonym dniem dzisiejszym. Pod tygodniami dzień pod kursorem jest
zapisany słownie w formacie daty z ustawień [Kraj](settings.md#kraj).

![Okno Kalendarz pokazujące styczeń 2026](shots/calendar.svg)

| Klawisz | Działanie |
|---|---|
| Strzałki | Przechodzenie z dnia na dzień |
| `PgUp`, `PgDn` | Poprzedni i następny miesiąc |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Poprzedni i następny rok |
| `M`, `Y` | Wybór miesiąca lub roku z listy |
| `T` | Przejście do dnia dzisiejszego; to samo robi przycisk *Dzisiaj* |
| `C` | Przełączanie między drugim kalendarzem a gregoriańskim |
| `Esc` | Zamknięcie kalendarza |

Menu *Kalendarz* ma te same polecenia i dwa dodatkowe. *System kalendarza* pokazuje miesiąc w innym kalendarzu,
na przykład hebrajskim, islamskim lub perskim. *Widok kalendarza* określa, co z niego jest pokazywane obok
miesiąca gregoriańskiego: sam jego miesiąc, dzień zapisany w nim słownie pod miesiącem gregoriańskim, jego miesiąc
z dniem gregoriańskim zapisanym słownie pod nim, albo oba miesiące obok siebie.

## Tablica znaków

`Ctrl+B` lub *Narzędzia > Tablica znaków* znajduje znak i wpisuje go w miejscu kursora.

![Okno Tablica znaków: bloki po lewej, znaki bloku Basic Latin oraz nazwa i kody wybranego znaku](shots/character-table.svg)

- *Szukaj* znajduje znaki po nazwie, na przykład `arrow` lub `euro`.
- Lista po lewej wybiera grupę znaków, a pole pod nią zawęża grupy według nazwy.
- Siatka po prawej pokazuje grupę. Znak pod kursorem jest opisany na dole.
- *Wstaw* wpisuje znak, a *Kopiuj* umieszcza go w schowku.

W terminalu ustawionym na zwykłe znaki ASCII tablica jest *Tablicą ASCII* z DOS Navigatora: 256 znaków, z kodem
znaku pod kursorem dziesiętnie i szesnastkowo.

## SmartPad

`Alt+Q` lub *SmartPad* w menu `≡` otwiera notatnik zachowywany między sesjami. Przy każdym otwarciu dopisuje na
końcu wiersz z datą i godziną i ustawia pod nim kursor, dzięki czemu notatnik czyta się jak dziennik. Jest to
okno [edytora](editor.md) i zapisuje się samo przy zamknięciu.

## Menu systemowe

Menu `≡`, na lewym końcu paska menu, zawiera to, co dotyczy Navigatora jako całości.

| Pozycja | Działanie |
|---|---|
| *O programie* | Pokazuje wersję, licencję i autora |
| *Paleta poleceń* | Znajduje dowolne [polecenie](windows.md#paleta-poleceń) po kilku jego literach |
| *Odśwież ekran* | Maluje cały ekran od nowa, na tym, co zostawił na nim inny program |
| *Wygaszacz ekranu* | Od razu włącza wygaszacz ekranu |
| *Zrzut ekranu*, `Shift+Alt+Ins` | Kopiuje prostokąt ekranu do schowka |
| *Ekran użytkownika*, `Alt+F5` | Pokazuje [konsolę](console.md#konsola) do naciśnięcia klawisza |
| *Okno wyjścia*, `Ctrl+O` | Chowa okna, by można było pisać w konsoli, i przywraca je |
| *SmartPad*, `Alt+Q` | Otwiera [notatnik](#smartpad) |
| *Kosz wł./wył.* | Pokazuje lub ukrywa kosz, na który upuszcza się pliki, by je usunąć |
| *Gry > Tetris i Pentix*, `Alt+F9` | Otwiera [grę](game.md) |

`Alt+X` kończy pracę Navigatora. Najpierw pyta; *Nie pytaj ponownie* w pytaniu lub *Wyjście z programu* na stronie
[Potwierdzenia](settings.md#potwierdzenia) wyłącza to pytanie.
