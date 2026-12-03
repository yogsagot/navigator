# Połączenia

Jak umieścić panel na serwerze i jak przechowywane są używane połączenia. Czym jest każdy rodzaj miejsca i jakie
są inne sposoby, by do niego dotrzeć, opisuje strona [Miejsca inne niż dysk](drives.md).

## Menedżer połączeń

Każda pozycja menu *Narzędzia > Połączenie*, na przykład *SSH (SFTP)* (`Alt+F11`), otwiera okno z połączeniami
zapamiętanymi dla danego protokołu po lewej stronie i wierszami jednego połączenia po prawej.

![Okno Połączenie SSH (SFTP): trzy zapisane połączenia po lewej, a po prawej nazwa, host, login, port i katalog pierwszego z nich](shots/link-manager.svg)

- Okno otwiera się z pustymi wierszami. Aby połączyć się bez zapamiętywania połączenia, należy je wypełnić i
  nacisnąć *Połącz*.
- Wybranie połączenia z listy *Zapisane* wstawia je do wierszy. Dwukrotne kliknięcie łączy się z nim.
- *Nowe* tworzy zapamiętane połączenie pod nazwą, którą można nadpisać. *Zapisz* zachowuje wprowadzone zmiany;
  zmienione połączenie jest oznaczone `*`, a przy przejściu do innego pada pytanie, czy je zapisać. *Usuń* usuwa
  połączenie.
- *Połącz* przenosi tam aktywny panel. Wywołane z *Narzędzia > Zdalna powłoka* otwiera zamiast tego powłokę w
  oknie.

Wiersze są takie jak w [połączeniu](#połączenie). Każdy pamięta, co zawierał wcześniej; `Down` w wierszu
otwiera jego historię.

Menedżer SSH ma jeszcze trzy:

- *Opcje ssh* są przekazywane do `ssh` przy otwieraniu zdalnej powłoki.
- *Tunele* ustawia [przekierowania portów](#przekierowania-portów) połączenia.
- *Kopiuj klucz* umieszcza jeden z Twoich kluczy publicznych na serwerze, dzięki czemu późniejsze połączenia nie
  wymagają hasła.

*Konfiguruj* w menedżerze rclone uruchamia `rclone config`, aby skonfigurować zdalne zasoby.

## Połączenie

![Wypełnione okno Połączenie SSH (SFTP): host, login, port, katalog i nazwa oraz Zapamiętaj na liście połączeń](shots/connect.svg)

| Wiersz | Co to jest |
|---|---|
| *Host* | Nazwa lub adres serwera. Dla SSH działa nazwa `Host` z `~/.ssh/config`, a to, co podaje ten plik, uzupełnia pozostawione puste pola loginu i portu |
| *Login* | Użytkownik, jako który następuje połączenie |
| *Port* | Port, gdy nie jest to zwykły port protokołu |
| *Katalog* | Miejsce na serwerze, od którego zaczyna panel |
| *Nazwa* | Nazwa, pod którą połączenie jest zapamiętane |

Wiersze nieco różnią się między protokołami: połączenie FTP ma *Szyfruj TLS*, co czyni z niego FTPS, a miejsce
GVfs/KIO ma tylko *Nazwa* i *URI*.

*Zapamiętaj na liście połączeń* zapisuje połączenie pod jego nazwą, aby można było połączyć się ponownie jednym
krokiem.

## Hasła i frazy hasła

O hasło serwera albo frazę hasła klucza prywatnego program pyta, gdy połączenie tego wymaga. *Zapisz w pęku
kluczy* zapamiętuje je w pęku kluczy pulpitu, więc pytanie się nie powtarza. Pole jest widoczne tylko tam, gdzie
istnieje pęk kluczy, w którym można je przechować.

## Nieznany klucz hosta

Przy pierwszym połączeniu z serwerem SSH jego klucza hosta nie ma w `~/.ssh/known_hosts` i pada pytanie, czy
kontynuować, tak jak pyta `ssh`.

![Pytanie Nieznany host SSH: host, typ jego klucza i odcisk oraz przyciski Akceptuj, Zapisz i Anuluj](shots/host-key.svg)

- *Akceptuj* ufa kluczowi tylko dla tego połączenia.
- *Zapisz* dodatkowo zapisuje go w `~/.ssh/known_hosts`, więc pytanie się nie powtórzy.
- *Anuluj* nie łączy.

Przed zaakceptowaniem należy porównać pokazany odcisk z odciskiem otrzymanym od administratora serwera.

## Przekierowania portów

*Tunele* w menedżerze SSH wymienia przekierowania portów połączenia. *Dodaj*, *Edytuj* i *Usuń* zmieniają listę,
która jest przechowywana wraz z połączeniem, gdy zostanie ono zapisane.

![Okno Przekierowania portów: dwa przekierowania lokalne, jedno zdalne i jedno dynamiczne SOCKS, z przyciskami Dodaj, Edytuj i Usuń](shots/port-forwards.svg)

| Rodzaj | Co robi |
|---|---|
| *Lokalne (-L)* | Port na tym komputerze prowadzi do celu, osiąganego z serwera |
| *Zdalne (-R)* | Port na serwerze prowadzi do celu, osiąganego z tego komputera |
| *Dynamiczne, SOCKS (-D)* | Port na tym komputerze jest serwerem proxy SOCKS przez serwer |

*Adres nasłuchu* i *Port nasłuchu* to koniec, który czeka na połączenia, a *Host docelowy* i *Port docelowy* to
miejsce, do którego są one wysyłane. Przekierowanie dynamiczne nie ma celu.

## Zapisane połączenia

*Narzędzia > Zapisane połączenia* wymienia w jednym oknie zapamiętane połączenia wszystkich protokołów. *Połącz*
otwiera połączenie pod kursorem, *Edytuj* je zmienia, *Dodaj* tworzy nowe, a *Usuń* je usuwa. Zmiany są
zachowywane po wyjściu przyciskiem *OK*.

![Okno Zapisane połączenia: pięć połączeń przez SFTP, FTP, SMB i S3, każde z nazwą, protokołem i serwerem](shots/saved-links.svg)

*Narzędzia > Rozłącz*, `Alt+H`, zamyka połączenie; panel, który je pokazywał, wraca na dysk.
