# Poczta

Wtyczka mail otwiera pliki poczty tak, jak Navigator otwiera zip: `Enter` na pliku `.eml` (jedna wiadomość) lub
`.mbox` (skrzynka pocztowa z wieloma wiadomościami) wchodzi do jego wnętrza. To, co jest w środku, obejrzysz klawiszem
`F3`, a załączniki skopiujesz do drugiego panelu klawiszem `F5`. Niczego w środku nie można zmienić.

## Co jest w środku

Plik `.mbox` zawiera po jednym katalogu na każdą wiadomość, ponumerowanym w kolejności, w jakiej wiadomości występują
w pliku, z datą i tematem: `12 2026-12-01 Faktura za listopad`. Plik `.eml` zawiera te same pliki bezpośrednio.

| Plik | Co to jest |
|---|---|
| `message.txt` | Od kogo i do kogo, data i temat, a potem tekst wiadomości |
| `message.html` | Wersja HTML wiadomości, jeśli ją ma (`F3` pokazuje ją wyrenderowaną) |
| `message.eml` | Wiadomość taka, jaka jest w pliku, razem ze wszystkimi nagłówkami |
| Każdy załącznik | Pod własną nazwą. Dwa załączniki o tej samej nazwie są numerowane (`data (2).csv`); załącznik bez nazwy nazywa się `attachment-N` |
| Przekazana wiadomość | Jako `Subject.eml`, do którego z kolei wchodzi `Enter` |

## Inne pliki poczty

Plik poczty bez jednego z tych rozszerzeń — `Inbox` Thunderbirda, pojedynczy plik z katalogu Maildir — otwiera się
klawiszami `Ctrl+PgDn` (`Plik > Archiwum > Otwórz archiwum`) na nim.

Duża skrzynka jest czytana raz, przy otwieraniu, pod okienkiem, które przerywa `Esc`.

## Ustawienia

`[plugin_mail] enter_opens_mail` w `navigator.ini` (początkowo włączone): gdy jest wyłączone, `Enter` na pliku `.eml`
lub `.mbox` otwiera go jak każdy inny plik, w twoim programie pocztowym; `Ctrl+PgDn` nadal wchodzi do środka. Zmiana
działa od następnego uruchomienia.
