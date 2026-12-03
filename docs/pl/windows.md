# Okna

Menedżery plików, podglądy, edytory i narzędzia otwierają się każdy we własnym oknie na pulpicie. Układa je menu
*Okno*.

## Praca z oknami

| Klawisz | Co robi |
|---|---|
| `F9` | Przechodzi do następnego okna |
| `Shift+F9` | Przechodzi do poprzedniego okna |
| `Alt+0` | Wyświetla listę okien |
| `Alt+Z` | Powiększa okno na cały pulpit i z powrotem |
| `Ctrl+F5` | Przesuwa okno strzałkami albo zmienia jego rozmiar klawiszem `Shift` ze strzałkami; `Enter` je zostawia, `Esc` przywraca poprzednie |
| `Ctrl+F4` | Zamyka okno |

*Okno > Sąsiadująco* i *Kaskada* układają wszystkie okna naraz, a *Zamknij wszystkie* zamyka je wszystkie. Myszą
okno przeciąga się za górną krawędź, jego rozmiar zmienia się za prawy dolny róg, a kliknięcie okna przenosi je na
wierzch.

Każde okno ma numer, widoczny na liście okien.

## Dwa widoki jednego tekstu

*Okno > Nowy widok* lub *Edytor > Plik > Nowy widok* otwiera drugie okno z tekstem edytora znajdującego się na
wierzchu. Oba pokazują ten sam tekst: to, co wpiszesz w jednym, pojawia się w drugim, i mają wspólną historię
cofania i wspólny zapis. Każde ma własny kursor, przewijanie i blok, więc można pracować naraz w dwóch miejscach
długiego pliku.

## Operacje w tle

Kopiowanie, przenoszenie lub usuwanie można przenieść do tła przyciskiem *W tle* w jego oknie postępu. Procent na
pasku menu pokazuje wtedy, jak daleko jest operacja, a `?`, że czeka na odpowiedź. *Okno > Operacje w tle* lub
kliknięcie procentu przywraca okno postępu; gdy działa więcej niż jedna operacja, najpierw wyświetla ich listę, od
najstarszej, z kursorem na tej, która czeka na odpowiedź.

## Zapisywanie pulpitu

*Opcje > Zapisz pulpit* zapamiętuje otwarte okna: każdy menedżer plików z katalogami, widokami i sortowaniem jego
paneli, każdy edytor na jego pliku i miejscu, każdy podgląd na jego pliku i miejscu, każdą tabelę na jej rekordzie,
okno drzewa, okno Woluminy, kalkulator, kalendarz oraz położenie każdego okna. *Opcje > Wczytaj pulpit* zamyka
okna otwarte w tej chwili i przywraca zapamiętane; aktywny panel pozostaje w katalogu, w którym jest teraz, chyba
że na stronie [Start](settings.md#start) w ustawieniach zaznaczono *Zachowaj katalog*. Gdy jest tam zaznaczone
*Autozapis pulpitu*, pulpit jest zapisywany przy wyjściu z programu i przywracany przy następnym uruchomieniu;
katalogi podane w [wierszu poleceń](command-line.md) mają pierwszeństwo przed zapisanymi.

## Lista okien

`Alt+0` lub *Okno > Lista* wyświetla listę otwartych okien, zaczynając od tego na wierzchu.

![Okno Menedżer okien z listą czterech okien: edytora, podglądu, kalkulatora i menedżera plików](shots/window-list.svg)

- *OK* lub `Enter` przechodzi do okna pod kursorem.
- Cyfra przechodzi od razu do okna o tym numerze.
- *Zamknij* zamyka okno pod kursorem. Lista pozostaje otwarta, więc można zamknąć kilka okien.
- *Anuluj* zostawia wszystko bez zmian.

## Paleta poleceń

`Alt+Shift+P` lub *Paleta poleceń* w menu `≡` wyświetla wszystkie polecenia, które mają zastosowanie w danym
miejscu: pozycje menu, w tym własne menu aktywnego okna, oraz polecenia uruchamiane tylko klawiszem. Przy każdym
widać jego klawisz, a polecenie, którego nie można teraz uruchomić, jest wyszarzone.

![Paleta poleceń z wpisanym „copy” i trzema pasującymi poleceniami](shots/command-palette.svg)

Wpisz kilka liter polecenia, po kolei, aby zawęzić listę. `Enter` uruchamia polecenie pod kursorem, a `Esc` zamyka
listę.
