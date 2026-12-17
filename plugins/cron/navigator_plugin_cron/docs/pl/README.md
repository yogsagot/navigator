# Cron

Wtyczka cron pokazuje w jednym oknie wszystko, co na tym komputerze uruchamia się według harmonogramu: twój własny
crontab, systemowe pliki crontab (`/etc/crontab` i `/etc/cron.d`) oraz timery systemd, zarówno systemowe, jak i twoje
własne.

## Okno

`Narzędzia > Wtyczki > Zadania cron i timery...` je otwiera. Każdy wiersz to zadanie lub timer, a na górze jest to, co
uruchomi się najwcześniej:

| Kolumna | Co pokazuje |
|---|---|
| *Następne* | Kiedy uruchomi się następnym razem, wyliczone z harmonogramu (dla timera tak, jak podaje systemd); `@reboot` dla zadania uruchamianego przy starcie systemu |
| *Harmonogram* | Harmonogram cron (`*/15 * * * *`, `@daily`) albo *timer* |
| *Użytk.* | Jako kto jest uruchamiane |
| *Źródło* | `crontab` dla twoich, nazwa pliku systemowego albo jednostka timera (*(twój)* dla twoich własnych) |
| *Polecenie* | Co jest uruchamiane albo usługa, którą timer uruchamia |

Podpowiedź wiersza mówi, kiedy timer ostatnio się uruchomił i w którym wierszu którego pliku jest zadanie. Zadanie,
które według swojego harmonogramu już się nie uruchomi, jest przyciemnione. `Ctrl+R` odczytuje wszystko ponownie.

## Klawisze

| Klawisz | Działanie |
|---|---|
| `F4`, `Enter` | *Edytuj*: twój crontab albo plik systemowy, w którym jest zadanie, w edytorze Navigatora |
| `Ins` | *Nowy*: twój crontab w edytorze, z wierszem objaśniającym, jak zapisuje się zadanie |
| `F3` | *Dziennik*: dziennik usługi timera, śledzony w podglądzie (cron zapisuje wyjście swoich zadań do dziennika systemowego albo wysyła je pocztą) |
| `F5` | *Uruchom teraz*: usługa timera jest uruchamiana od razu; polecenie zadania cron trafia do wiersza poleceń, abyś mógł je przeczytać i uruchomić |

## Edycja twojego crontaba

`F4` na jednym z twoich zadań (lub `Ins`) otwiera twój crontab w edytorze. Gdy go zapiszesz (`F2`), zostanie
zainstalowany poleceniem `crontab`, a okno odczyta go ponownie. Jeśli cron go odrzuci -- z powodu błędu w
harmonogramie -- pokazane zostanie, co powiedział cron, i nic się nie zmieni: popraw wiersz i zapisz ponownie.

Systemowe pliki crontab otwierają się takie, jakie są; ich zapisanie wymaga uprawnień roota, które edytor proponuje
(*Jako root*). Timer jest jednostką systemd: edytuj go w `Narzędzia > Wtyczki > Usługi` (`F4`).
