# Mail

Binubuksan ng mail plugin ang mga mail file gaya ng pagbubukas ng Navigator sa isang zip: pumapasok sa loob nito ang `Enter` sa isang `.eml` (isang mensahe) o isang `.mbox` (isang mailbox ng maraming mensahe). Tingnan ang laman gamit ang `F3`, at kopyahin palabas ang mga attachment sa kabilang panel gamit ang `F5`. Walang anuman sa loob ang mababago.

## Ano ang nasa loob

May isang direktoryo ang isang `.mbox` para sa bawat mensahe, may numero ayon sa pagkakasunod nila sa file, kasama ang petsa at ang subject: `12 2026-12-01 Invoice para sa Nobyembre`. Nasa isang `.eml` nang direkta ang parehong mga file.

| File | Ano ito |
|---|---|
| `message.txt` | Kung kanino ito galing at para kanino, ang petsa at ang subject, pagkatapos ang teksto ng mensahe |
| `message.html` | Ang HTML na bersyon ng mensahe, kapag mayroon ito (ipinapakita ito ng `F3` nang naka-layout) |
| `message.eml` | Ang mensahe gaya ng nasa file, kasama ang mga header at lahat |
| Bawat attachment | Sa sarili nitong pangalan. Nilalagyan ng numero ang dalawang attachment na iisa ang pangalan (`data (2).csv`); `attachment-N` ang tawag sa walang pangalan |
| Isang ipinasang mensahe | Bilang `Subject.eml`, na pinapasok din naman ng `Enter` |

## Iba pang mail file

Ang mail file na walang isa sa mga extension na ito (ang `Inbox` ng Thunderbird, isang file ng Maildir) ay binubuksan sa pamamagitan ng `Ctrl+PgDn` (`File > Archive > Buksan ang archive`) dito.

Isang beses binabasa ang malaking mailbox kapag binuksan ito, sa ilalim ng kahon ng progreso na napapahinto ng `Esc`.

## Mga setting

`[plugin_mail] enter_opens_mail` sa `navigator.ini` (naka-on sa simula): kapag naka-off, binubuksan ng `Enter` ang isang `.eml` o `.mbox` gaya ng anumang ibang file, sa iyong mail program; pumapasok pa rin sa loob ang `Ctrl+PgDn`. Magkakabisa ito sa susunod na pagsisimula.
