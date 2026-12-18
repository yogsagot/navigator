# Kontrola wersji

Wtyczka kontroli wersji oznacza pliki w panelach dla kopii roboczych Mercuriala, Subversion i Jujutsu, tak jak wtyczka
git oznacza je dla gita. W katalogu kopii roboczej każda zmieniona pozycja dostaje literę po nazwie, w kolorach pozycji
*VCS* z `Opcje > Kolory`:

| Litera | Znaczenie |
|---|---|
| `M` | Zmieniony |
| `A` | Dodany |
| `D` | Usunięty lub brak go na dysku |
| `R` | Przemianowany lub zastąpiony |
| `U` | W konflikcie |
| `?` | Nieśledzony (Mercurial i Subversion; Jujutsu śledzi każdy plik) |
| `!` | Ignorowany, gdy tak ustawiono w ustawieniach |

Katalog dostaje najsilniejszą literę spośród tego, co zmieniono w nim, więc zmianę można prześledzić od góry w dół.

Litery są odczytywane przez uruchomienie w tle `hg status`, `svn status` lub `jj diff --summary`, gdy panel wczytuje
swój katalog: panel na nie nie czeka, a pojawiają się chwilę później. Są odczytywane ponownie za każdym razem, gdy
panel jest wczytywany ponownie (`Ctrl+R`, po kopiowaniu, przy zapisie pliku). Nic nie jest zapisywane w kopii roboczej i o nic nie jest pytany
serwer: stan w Subversion pochodzi wyłącznie z kopii roboczej. Jujutsu najpierw zapisuje zmiany w kopii roboczej, jak
każde polecenie `jj`.

Polecenie dla każdego rodzaju musi być zainstalowane (`hg`, `svn`, `jj`); bez niego kopie robocze tego rodzaju po
prostu nie pokazują liter.

## Jujutsu i git razem

Repozytorium Jujutsu utworzone przez `jj git init --colocate` jest też repozytorium gita i widać w nim litery wtyczki
git. Wtyczka zostawia takie repozytorium gitowi, chyba że ustawiono *colocated_jj*: wtedy litera Jujutsu też jest
pokazywana, na lewo od litery gita.

## Ustawienia

W `navigator.ini`, w sekcji `[plugin_vcs]`:

| Ustawienie | Działanie |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Każdy rodzaj włączony lub wyłączony (początkowo wszystkie włączone) |
| `colocated_jj` | Litery Jujutsu w repozytorium, które jest też repozytorium gita (początkowo wyłączone) |
| `show_ignored` | Oznaczanie ignorowanych plików przez `!` (początkowo wyłączone: w dużych kopiach roboczych jest wolniejsze) |
