# Posta

mail osagarriak posta-fitxategiak irekitzen ditu Navigator-ek zip bat irekitzen duen bezala: `.eml` baten (mezu bat) edo `.mbox` baten (mezu askoko postontzia) gainean `Enter` sakatzean barrura sartzen da. Ikusi barruan dagoena `F3` teklarekin, eta kopiatu eranskinak beste panelera `F5` teklarekin. Barruko ezer ezin da aldatu.

## Zer dagoen barruan

`.mbox` batek karpeta bat du mezu bakoitzeko, mezuak fitxategian dauden ordenan zenbakituta, data eta gaiarekin: `12 2026-12-01 Azaroko faktura`. `.eml` batek fitxategi berak ditu zuzenean.

| Fitxategia | Zer den |
|---|---|
| `message.txt` | Norena den eta norentzat, data eta gaia, eta ondoren mezuaren testua |
| `message.html` | Mezuaren HTML bertsioa, baldin badu (`F3` teklak formatuarekin erakusten du) |
| `message.eml` | Mezua fitxategian dagoen bezala, goiburu eta guzti |
| Eranskin bakoitza | Bere izenarekin. Izen bereko bi eranskin zenbakitu egiten dira (`data (2).csv`); izenik gabekoak `attachment-N` du izena |
| Birbidalitako mezu bat | `Subject.eml` gisa; `Enter` teklak hartan ere sartzen da bere aldetik |

## Beste posta-fitxategi batzuk

Luzapen horietako bat ez duen posta-fitxategi bat (Thunderbird-en `Inbox`, Maildir bateko fitxategi bakar bat) haren gainean `Ctrl+PgDn` (`Fitxategia > Artxiboa > Ireki artxiboa`) sakatuta irekitzen da.

Postontzi handi bat behin irakurtzen da irekitzean, `Esc` teklak geldiarazten duen aurrerapen-koadro baten azpian.

## Ezarpenak

`[plugin_mail] enter_opens_mail` `navigator.ini` fitxategian (hasieran aktibatuta): desaktibatuta badago, `.eml` edo `.mbox` baten gaineko `Enter` teklak beste edozein fitxategi bezala irekitzen du, zure posta-programan; `Ctrl+PgDn` teklak barrura sartzen jarraitzen du. Hurrengo abioan hartzen du eragina.
