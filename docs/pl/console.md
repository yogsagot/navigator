# Wiersz poleceń i konsola

Pod panelami znajduje się wiersz poleceń, a za oknami konsola: terminal, w którym działa Twoja powłoka.

## Wiersz poleceń

Wszystko, co wpisujesz, gdy klawiatura należy do panelu, trafia do wiersza poleceń. `Enter` uruchamia to w
powłoce, w katalogu aktywnego panelu, a wynik pojawia się w konsoli.

![Wiersz poleceń z wpisanym 'cat s' i listą dwóch nazw, które go uzupełniają](shots/completion.svg)

| Klawisz | Działanie |
|---|---|
| `Enter` | Uruchomienie polecenia |
| `Ctrl+Enter` | Wstawienie do wiersza nazwy pliku pod kursorem |
| `Ctrl+E`, `Ctrl+X` | Przywołanie poprzedniego i następnego polecenia |
| `Tab` | Uzupełnienie wpisywanego wyrazu, gdy wiersz zawiera tekst |
| `Esc` | Wyczyszczenie wiersza |

Gdy wiersz zawiera tekst, `Left`, `Right`, `Home` i `End` służą do jego edycji. `Enter` na programie w panelu
uruchamia go.

Po wykonaniu polecenia panele odczytują ponownie swoje katalogi, a aktywny panel podąża za powłoką, jeśli
polecenie zmieniło katalog.

## Konsola

`Ctrl+O` chowa okna i pokazuje konsolę; ponowne `Ctrl+O` przywraca okna. Gdy okna są schowane, klawisze trafiają
do powłoki lub do programu w niej uruchomionego.

![Konsola: dwa polecenia wpisane po znaku zachęty powłoki, ls -l i git status --short, z ich wynikiem, a na dole wiersz poleceń](shots/console.svg)

`Shift+PgUp` i `Shift+PgDn` przewijają wstecz to, co konsola wyświetliła, a `Shift+Up` i `Shift+Down` przewijają
o jeden wiersz.

Program uruchomiony w konsoli dostaje każdy klawisz, łącznie z `F1` i `F10`; najpierw należy zakończyć program w
jego własny sposób.

## Polecenie w oknie

Polecenie może działać we własnym oknie, obok paneli, zamiast w konsoli. Należy zacząć wiersz poleceń od `&`
albo nacisnąć `Shift+Enter` zamiast `Enter`.

![Zdalna powłoka w oknie zatytułowanym ssh backup@files.example.org: powitanie serwera i polecenie df z wynikiem](shots/command-window.svg)

Program w oknie dostaje każdy klawisz oprócz tych, które wysuwają na wierzch inne okno. Gdy się zakończy, okno
zachowuje jego wynik, a tytuł mówi, jak się zakończył; `Esc` lub `Enter` zamyka okno. Zamknięcie okna w czasie
działania programu kończy program.

*Narzędzia > Zdalna powłoka* otwiera w takim oknie powłokę na serwerze, w kontenerze lub na urządzeniu.

## Wykonanie polecenia

*Plik > Wykonaj polecenie OS* pyta o polecenie w polu, które dzieli historię z wierszem poleceń.

- *W oknie* uruchamia je we własnym oknie, a nie w konsoli.
- *Powiększone* otwiera to okno na cały pulpit.
- *Modalne* zatrzymuje klawiaturę w tym oknie, dopóki nie zostanie zamknięte.

## Historia poleceń

`Alt+F8` lub *Narzędzia > Historia poleceń* wyświetla listę wpisanych poleceń, najnowsze na końcu.

![Okno Historia poleceń: sześć poleceń, pierwsze oznaczone jako zachowane, i przyciski Uruchom, Wstaw, Edytuj, Usuń i Anuluj](shots/command-history.svg)

- *Uruchom* lub `Enter` uruchamia polecenie pod kursorem.
- *Wstaw* umieszcza je w wierszu poleceń bez uruchamiania.
- *Edytuj* zmienia je w oknie; zmienione polecenie staje się najnowszym.
- *Usuń* lub `Del` usuwa je z historii.

Pisanie na liście trafia do pola *Filtr* nad nią, a lista pokazuje tylko polecenia zawierające ten tekst, bez względu na wielkość liter; `Esc` czyści pole, podobnie jak *X* obok niego.

*Narzędzia > Wyszukiwanie rozmyte*, `Alt+Shift+F8`, przeszukuje programem `fzf` polecenia wpisane tutaj i w powłoce.

## Historie plików

`Alt+PgDn` wyświetla listę wcześniej oglądanych plików, a `Alt+PgUp` wcześniej edytowanych; w menu *Narzędzia* są
to *Historia podglądu* i *Historia edycji*. *Otwórz* ponownie otwiera plik pod kursorem, a *Usuń wpis* usuwa go z
listy.
