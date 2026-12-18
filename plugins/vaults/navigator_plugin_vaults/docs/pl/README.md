# Sejfy

Wtyczka vaults otwiera zaszyfrowane sejfy w panelu: podaje się hasło, a panel pokazuje pliki w środku, odszyfrowane, do
pracy jak w każdym katalogu. Zamknięcie sejfu ponownie go blokuje.

| Rodzaj | Czym jest sejf | Wymaga |
|---|---|---|
| gocryptfs | Katalog zawierający `gocryptfs.conf` | `gocryptfs` i FUSE |
| CryFS | Katalog zawierający `cryfs.config` | `cryfs` i FUSE |
| VeraCrypt | Plik woluminu, `.hc` (lub `.tc` TrueCrypta) | `veracrypt` i uprawnienia do montowania (prosi o nie przez sudo) |

Rodzaj, którego program nie jest zainstalowany, mówi, co należy zainstalować.

## Otwieranie

- `Enter` na `gocryptfs.conf` lub `cryfs.config` sejfu albo na woluminie VeraCrypt.
- `Dysk > Wtyczki > Zaszyfrowane sejfy > Otwórz sejf...`: sejf pod kursorem albo katalog sejfu, w którym jest panel.
- *Otwórz sejf...* w menu prawego przycisku myszy (pod *Wtyczki*) sejfu.

O hasło pyta okno (ponownie, jeśli było błędne) i jest ono przekazywane narzędziu poufnie: nigdy nie pojawia się w
wierszu poleceń, który mogliby zobaczyć inni użytkownicy. Sejf jest otwierany w prywatnym katalogu Navigatora, a panel
przechodzi tam. Otwarte sejfy są wymienione w oknie `Alt+F1`/`Alt+F2`.

## Zamykanie

`Dysk > Wtyczki > Zaszyfrowane sejfy > Zamknij sejf` zamyka sejf, w którym jest panel (lub pyta który, gdy otwartych
jest kilka), a *Zamknij wszystkie* zamyka każdy z nich. Każdy panel znajdujący się w środku najpierw wraca do katalogu,
w którym leży sejf, tak by nic nie trzymało go otwartego; sejf jeszcze przez chwilę zajęty jest próbowany ponownie.

Gdy Navigator kończy pracę, otwarte przez niego sejfy są zamykane. Sejf pozostawiony otwarty przez sesję, która nie
zakończyła się normalnie, jest porządkowany przy następnym uruchomieniu.

## Ustawienia

W `navigator.ini`, w sekcji `[plugin_vaults]`:

| Ustawienie | Działanie |
|---|---|
| `enter_opens_vault` | `Enter` na pliku konfiguracyjnym lub woluminie sejfu otwiera sejf (początkowo włączone); wyłączone: `Enter` otwiera go jak każdy plik |
| `lock_on_exit` | Zamyka otwarte sejfy, gdy Navigator kończy pracę (początkowo włączone) |
