# Posta

Il plugin mail apre i file di posta come Navigator apre uno zip: `Enter` su un `.eml` (un messaggio) o su un `.mbox`
(una casella di posta con molti messaggi) vi entra. Con `F3` si vede ciò che contiene, e con `F5` si copiano gli
allegati nell'altro pannello. Nulla al suo interno può essere modificato.

## Che cosa contiene

Un `.mbox` contiene una directory per ogni messaggio, numerate nell'ordine in cui si trovano nel file, con la data e
l'oggetto: `12 2026-12-01 Fattura di novembre`. Un `.eml` contiene direttamente gli stessi file.

| File | Che cos'è |
|---|---|
| `message.txt` | Mittente e destinatari, la data e l'oggetto, poi il testo del messaggio |
| `message.html` | La versione HTML del messaggio, quando ne ha una (`F3` la mostra impaginata) |
| `message.eml` | Il messaggio così com'è nel file, intestazioni comprese |
| Ogni allegato | Con il proprio nome. Due allegati con lo stesso nome vengono numerati (`data (2).csv`); uno senza nome si chiama `attachment-N` |
| Un messaggio inoltrato | Come `Subject.eml`, in cui `Enter` entra a sua volta |

## Altri file di posta

Un file di posta senza una di queste estensioni — la `Inbox` di Thunderbird, un singolo file di una Maildir — si apre
con `Ctrl+PgDn` (`File > Archivio > Apri archivio`) su di esso.

Una casella di posta grande viene letta una sola volta all'apertura, sotto un riquadro che `Esc` interrompe.

## Impostazioni

`[plugin_mail] enter_opens_mail` in `navigator.ini` (attivo all'inizio): se disattivato, `Enter` su un `.eml` o un
`.mbox` lo apre come qualsiasi altro file, nel programma di posta; `Ctrl+PgDn` vi entra comunque. Ha effetto dal
successivo avvio.
