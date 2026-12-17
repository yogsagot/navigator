# Git

Wtyczka git wprowadza git do Navigatora: stan każdego pliku i gałąź w panelach oraz narzędzia git z PyCharm --
historię repozytorium z jego gałęziami, okno do dodawania zmian do poczekalni i ich commitowania oraz okno gałęzi.
Działa na repozytorium, w którym jest aktywny panel, i sama uruchamia polecenie `git`, więc potrzebuje tylko
zainstalowanego gita.

| Polecenie | Klawisz | Co otwiera |
|---|---|---|
| `Narzędzia > Wtyczki > Git > Historia` | `Ctrl+Shift+G` | [Historię](#historia) |
| `Narzędzia > Wtyczki > Git > Commit...` | `Alt+Shift+G` | [Okno commitu](#okno-commitu) |
| `Narzędzia > Wtyczki > Git > Gałęzie...` | `Ctrl+Shift+B` | [Gałęzie](#gałęzie) |

Klawisz, którego już używa inna wtyczka albo własne skróty klawiszowe, pozostaje wolny;
`Opcje > Konfiguracja > Skróty klawiszowe` pokazuje klawisze okien w sekcjach *Historia Git* i *Git commit*. Poza repozytorium polecenia są
wyszarzone, a menu podaje powód. Menu kontekstowe pliku w panelu (w sekcji *Wtyczki*) ma pozycję *Git: historia tego
pliku*, która otwiera historię tylko tego pliku.

## Historia

Po lewej są gałęzie: *Wszystkie gałęzie*, gałąź bieżąca (*HEAD*), gałęzie lokalne, zdalne pogrupowane według
repozytoriów zdalnych oraz tagi. `Enter` na jednej z nich pokazuje jej historię.

Po prawej są commity, od najnowszego, każdy z grafem commitów, gałęziami i tagami, które na nim stoją, tematem,
autorem, datą i krótkim hashem. Wpisywany tekst trafia do wiersza *Filtr* nad nimi, który zostawia commity, których
temat, autor lub hash zawiera każde wpisane słowo. Historia czyta tyle commitów, ile podano w
`Opcje > Ustawienia > Git` (na początku 1000).

Pod commitami jest commit spod kursora (jego hash, autor, data i cały opis) oraz zmienione w nim pliki. `Enter` lub
`F3` na pliku pokazuje go obok jego wersji sprzed commitu.

| Klawisz | Co robi |
|---|---|
| `Tab`, `Shift+Tab` | Przejście między gałęziami, commitami i plikami |
| `Enter` | Na gałęzi pokazuje jej historię; na commicie przechodzi do jego plików; na pliku pokazuje jego zmiany |
| `F3` | Plik spod kursora obok jego wersji sprzed commitu |
| `Ctrl+A` | Historia wszystkich gałęzi |
| `Ctrl+R` | Ponowne odczytanie repozytorium |
| `Esc` | Zamknięcie okna |

## Okno commitu

Zmiany w drzewie roboczym, w grupach *Konflikty*, *W poczekalni*, *Zmiany* i *Nieśledzone*, każdy plik z literą,
którą dają mu panele: `M` zmieniony, `A` dodany, `D` usunięty, `R` przemianowany, `?` nieśledzony, `U` w konflikcie.
Plik zmieniony zarówno w tym, co jest w poczekalni, jak i później, występuje dwa razy.

| Klawisz | Co robi |
|---|---|
| `Space`, `Ins` | Dodaje plik spod kursora do poczekalni albo go z niej wycofuje, jeśli już w niej jest; na nagłówku grupy działa na całą grupę. Dodanie pliku w konflikcie do poczekalni oznacza konflikt jako rozwiązany |
| `Gray +`, `Gray -` | Dodaje do poczekalni wszystkie zmiany, wycofuje z niej wszystko |
| `Enter`, `F3` | Plik obok jego drugiej wersji: plik w poczekalni obok wersji z HEAD, pozostałe obok tego, co jest w poczekalni |
| `F4` | Edycja pliku |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Ponowne odczytanie drzewa roboczego |

Opis commitu wpisuje się w wierszu *Opis* albo w całości w edytorze Navigatora przyciskiem *Opis...*: wystarczy go
tam zapisać, a okno go odbierze. Zaznaczenie *Popraw* zmienia ostatni commit zamiast tworzyć nowy; pusty opis jest
wtedy wypełniany opisem ostatniego commitu. *Commit* jest wyszarzony, dopóki nic nie jest w poczekalni i nie ma
opisu. *Wycofaj...* po pytaniu cofa zmiany w pliku spod kursora (albo w całej grupie, na jej nagłówku); plików,
których git nie śledzi, nie rusza.

Okno ponownie odczytuje drzewo robocze za każdym razem, gdy Navigator zapisze plik albo skończy kopiowanie,
przenoszenie lub usuwanie.

Inne wtyczki mogą dodawać do menu *Git* okna sposoby pisania opisu: pozycja wtyczki assistant *Zaproponuj opis (Asystent)...* pisze go na podstawie tego, co jest w poczekalni.

## Gałęzie

Okno z gałęziami: jego tytułem jest gałąź bieżąca, dalej *Nowa gałąź...*, *Przełącz na tag lub rewizję...*,
gałęzie lokalne i zdalne. Wybranie gałęzi otwiera to, co można z nią zrobić:

- *Przełącz* przełącza na nią. Gałąź zdalna jest pobierana jako nowa gałąź lokalna, która ją śledzi.
- *Nowa gałąź z...* tworzy gałąź zaczynającą się w tym miejscu i przełącza na nią.
- *Scal z bieżącą* scala ją z bieżącą gałęzią. Gdy scalanie zatrzyma się na konfliktach, informuje o tym okno:
  należy je rozwiązać, dodać pliki do poczekalni w oknie commitu i zrobić commit.
- *Zmień nazwę...* zmienia nazwę gałęzi lokalnej.
- *Usuń* po pytaniu usuwa gałąź lokalną. Gałąź, której commitów nie ma w żadnej innej gałęzi, jest usuwana dopiero
  po drugim pytaniu.

Gdy git odmawia (na przykład gdy w drzewie roboczym są zmiany, które przełączenie by nadpisało), pokazywany jest jego
własny komunikat. Po każdej zmianie panele i otwarte okna wtyczki ponownie odczytują repozytorium.

## Stan w panelach

W drzewie roboczym gita każdy plik i katalog wyświetlany w panelu kończy się literą, w kolorach pozycji *VCS* z
`Opcje > Kolory`:

| Litera | Znaczenie |
|---|---|
| `M` | Zmieniony |
| `A` | Dodany (w poczekalni) |
| `D` | Usunięty |
| `R` | Przemianowany lub skopiowany |
| `?` | Nieśledzony |
| `!` | Ignorowany |
| `U` | Niescalony: konflikt do rozwiązania |

Katalog dostaje najsilniejszą literę spośród tego, co zmieniono w nim (`U`, potem `M`, `D`, `R`, `A`, `?`);
ignorowany plik nic nie mówi o swoim katalogu. Tytuł panelu podaje gałąź oraz to, o ile wyprzedza ona swoją gałąź
nadrzędną (upstream) i o ile jest za nią (`main ↑2↓1`; odłączony HEAD pokazuje swój commit), a podpowiedź tytułu
mówi to samo słowami. Gałąź ustępuje miejsca, zanim ścieżka zostałaby skrócona tak, że nie dałoby się jej odczytać.

Git jest odczytywany po każdym wczytaniu listy plików, we własnym wątku wtyczki, więc wolny `git status` nigdy nie
wstrzymuje panelu. Przy włączonym *Autoodświeżanie paneli* (`Opcje > Menedżer plików > Ustawienia`) `git add` lub
`git commit` wykonane poza Navigatorem widać od razu. Odczytywany jest tylko dysk lokalny, nigdy archiwum ani lista
*Szukaj:*.

## Ustawienia

`Opcje > Ustawienia > Git`:

| Ustawienie | Co robi |
|---|---|
| *Commitów czytanych naraz* | Ile commitów czyta historia |
| *Rysuj graf commitów* | Graf obok tematów |
| *Otwieraj historię na wszystkich gałęziach* | Historia zaczyna od historii wszystkich gałęzi, w przeciwnym razie od gałęzi bieżącej |
| *Stan git* | Litera każdego pliku i gałąź w panelach ([Stan w panelach](#stan-w-panelach)) |
