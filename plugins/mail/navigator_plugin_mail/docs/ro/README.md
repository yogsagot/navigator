# E-mail

Pluginul mail deschide fișierele de e-mail așa cum Navigator deschide un zip: `Enter` pe un `.eml` (un mesaj) sau pe un
`.mbox` (o cutie poștală cu multe mesaje) intră în el. Vedeți ce este acolo cu `F3` și copiați atașamentele în
celălalt panou cu `F5`. Nimic dinăuntru nu poate fi modificat.

## Ce este înăuntru

Un `.mbox` conține câte un director pentru fiecare mesaj, numerotat în ordinea în care se află mesajele în fișier, cu
data și subiectul: `12 2026-12-01 Factura pentru noiembrie`. Un `.eml` conține aceleași fișiere direct.

| Fișier | Ce este |
|---|---|
| `message.txt` | De la cine este și către cine, data și subiectul, apoi textul mesajului |
| `message.html` | Versiunea HTML a mesajului, când are una (`F3` o afișează așezată în pagină) |
| `message.eml` | Mesajul așa cum este în fișier, cu tot cu antete |
| Fiecare atașament | Sub propriul nume. Două atașamente cu același nume sunt numerotate (`data (2).csv`); unul fără nume se numește `attachment-N` |
| Un mesaj redirecționat | Ca `Subject.eml`, în care `Enter` intră la rândul său |

## Alte fișiere de e-mail

Un fișier de e-mail fără una dintre aceste extensii – `Inbox` din Thunderbird, un singur fișier dintr-un Maildir – se
deschide cu `Ctrl+PgDn` (`Fișier > Arhivă > Deschidere arhivă`) pe el.

O cutie poștală mare este citită o singură dată, la deschidere, sub o fereastră pe care `Esc` o oprește.

## Setări

`[plugin_mail] enter_opens_mail` în `navigator.ini` (activată la început): dezactivată, `Enter` pe un `.eml` sau `.mbox`
îl deschide ca pe orice alt fișier, în programul dumneavoastră de e-mail; `Ctrl+PgDn` intră în continuare în el. Are
efect la următoarea pornire.
