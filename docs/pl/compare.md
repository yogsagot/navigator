# Porównywanie

## Porównywanie katalogów

*Panel > Porównaj katalogi* porównuje pliki obu paneli według nazw.

![Okno Porównaj katalogi: co porównywać i co zrobić z plikami, które się różnią](shots/compare-directories.svg)

- *Porównaj rozmiar*, *Porównaj czas*, *Porównaj atrybuty* i *Porównaj zawartość* wybierają, co sprawia, że dwa
  pliki o tej samej nazwie uznaje się za takie same. Tylko *Porównaj zawartość* odczytuje pliki i trwa dłużej.
- *Zaznacz* zaznacza w każdym panelu pliki, które nie mają odpowiednika w drugim. Skopiowanie zaznaczonych plików
  na drugą stronę uaktualnia drugi katalog.
- *Odznacz* zamiast tego usuwa zaznaczenie z tych plików.
- *Okno, rekurencyjnie* porównuje katalogi wraz z całą ich zawartością i otwiera okno Synchronizacja.

## Synchronizacja

Okno Synchronizacja wymienia każdy plik, który jest tylko po jednej stronie albo się różni, z katalogiem lewego
panelu po lewej. Każdy wiersz ma akcję: kopiuj na prawo, kopiuj na lewo, usuń lub pomiń. Okno proponuje jedną z
nich, a menu *Synchronizacja* zmienia ją dla wiersza pod kursorem albo dla wszystkich wierszy naraz.

![Okno Synchronizacja: trzy pliki, które się różnią, każdy z kierunkiem, w którym zostałby skopiowany, oraz rozmiary i daty po obu stronach](shots/synchronize.svg)

- *Synchronizuj*, `F5`, wykonuje akcje po zadaniu pytania.
- *Porównaj pliki*, `Enter` lub `F3`, pokazuje dwa pliki wiersza obok siebie.
- *Porównaj jeszcze raz*, `Ctrl+R`, ponownie odczytuje oba katalogi.
- *Pokaż tylko lewą*, *Pokaż tylko prawą*, *Pokaż różne* i *Pokaż identyczne* wybierają, które wiersze są
  wymienione.
- *Drzewo*, `Ctrl+T`, wyświetla wiersze jako drzewo katalogów.
- *Opcje* ustawia sposób porównywania plików oraz [maskę plików](panels.md#maski-plików) określającą, które pliki
  są brane pod uwagę.

### Opcje

*Opcje* w oknie Synchronizacja ustawiają, co i jak jest porównywane. *OK* ponownie porównuje oba katalogi.

- *Maska plików* wybiera pliki brane pod uwagę; pusta porównuje wszystko. Wzorce rozdziela się znakiem `;`. Znak
  `-` przed wzorcem wyklucza jego pliki, a `/` po wzorcu oznacza katalogi: `*.py;-.git/`.
- *Czasy są równe* mówi, jak bliskie muszą być dwa czasy: *Dokładnie, co do sekundy*, *W granicach 2 sekund
  (FAT)* lub *W granicach minuty (FTP)*.
- *Lub różnica dokładnie godziny* uznaje za równe także czasy różniące się o godzinę, co na dysku FAT powoduje
  zmiana czasu letniego.
- *Asymetrycznie: prawa staje się kopią lewej* proponuje usunięcie tego, co ma tylko prawa strona, i skopiowanie
  na prawo każdego pliku, który się różni, bez względu na to, który jest nowszy.

## Porównywanie plików

*Plik > Porównaj pliki* pokazuje dwa pliki obok siebie z zaznaczonymi różnicami. Bierze dwa zaznaczone pliki
aktywnego panelu. Gdy nic nie jest zaznaczone, bierze plik pod kursorem i plik o tej samej nazwie w drugim
panelu, a gdy takiego nie ma, plik pod kursorem drugiego panelu.

![Dwie wersje pliku obok siebie z zaznaczonymi zmienionymi i dodanymi wierszami](shots/compare-files.svg)
