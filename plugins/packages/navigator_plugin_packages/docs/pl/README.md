# Pakiety

Wtyczka packages mówi, z którego zainstalowanego pakietu pochodzi plik, i pozwala przeglądać, co zainstalował każdy
pakiet. Odczytuje własną bazę pakietów systemu: bazę dpkg w systemach Debian i Ubuntu, pacman w systemie Arch, rpm w
systemach Fedora i openSUSE.

## Kolumna Pakiet

Okno *Ustawienia kolumn* (`Alt+K`) ma dla widoku szczegółowego kolumnę *Pakiet*, na początku wyłączoną: pakiet, który
zainstalował dany plik. Pliki, których nie zainstalował żaden pakiet, i katalogi współdzielone przez kilka pakietów nie
pokazują nic. `Alt+B` (kolejność sortowania) ma *wg pakietu*.

Gdy kolumna zostanie pokazana po raz pierwszy, baza pakietów jest odczytywana w tle, co w systemie z wieloma pakietami
trwa kilka sekund; kolumna wypełnia się, gdy to się skończy. Ponownie jest odczytywana dopiero po zainstalowaniu lub
usunięciu pakietów.

## Pakiet tego pliku

*Pakiet tego pliku* w menu prawego przycisku myszy na pliku (pod *Wtyczki*) mówi, który pakiet go zainstalował, wraz z
wersją, i proponuje pokazanie wszystkich plików tego pakietu jako listy wyników wyszukiwania, aby je przejrzeć lub
skopiować; `..` wraca do katalogu.

W systemie, w którym `/bin` jest dowiązaniem do `/usr/bin`, plik zostanie znaleziony niezależnie od tego, którą z dwóch
ścieżek podał jego pakiet.

## Zainstalowane pakiety

`Narzędzia > Połączenie > Zainstalowane pakiety...` lub adres `pkg:///` otwiera panel ze wszystkimi zainstalowanymi
pakietami i ich rozmiarem po instalacji. Wewnątrz pakietu są pliki, które zainstalował, w swoich katalogach, takie,
jakie są teraz na dysku: `F3` wyświetla jeden, a `F5` kopiuje go na zewnątrz. Niczego nie można tam zmienić.

W tym panelu *Przejdź do pliku na dysku* w menu prawego przycisku myszy (pod *Wtyczki*) przenosi panel do pliku, tam,
gdzie naprawdę się znajduje.
