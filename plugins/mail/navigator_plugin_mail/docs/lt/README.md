# Paštas

Pašto papildinys atveria pašto failus taip, kaip Navigator atveria zip: `Enter` ant `.eml` (vienas laiškas) arba
`.mbox` (daug laiškų turinti pašto dėžutė) įeina į jį. Tai, kas jame yra, peržiūrėkite su `F3`, o priedus nukopijuokite
į kitą skydelį su `F5`. Viduje nieko pakeisti negalima.

## Kas yra viduje

`.mbox` viduje yra po vieną katalogą kiekvienam laiškui, sunumeruotą ta tvarka, kuria laiškai yra faile, su data ir
tema: `12 2026-12-01 Lapkričio sąskaita`. `.eml` viduje tie patys failai yra tiesiogiai.

| Failas | Kas tai |
|---|---|
| `message.txt` | Nuo ko ir kam, data ir tema, po to laiško tekstas |
| `message.html` | Laiško HTML versija, kai ji yra (`F3` ją rodo sumaketuotą) |
| `message.eml` | Laiškas toks, koks jis yra faile, su visomis antraštėmis |
| Kiekvienas priedas | Savo vardu. Du priedai tuo pačiu vardu sunumeruojami (`data (2).csv`); priedas be vardo vadinamas `attachment-N` |
| Persiųstas laiškas | Kaip `Subject.eml`, į kurį savo ruožtu įeina `Enter` |

## Kiti pašto failai

Pašto failas be vieno iš šių plėtinių -- Thunderbird `Inbox`, atskiras Maildir failas -- atveriamas paspaudus ant jo
`Ctrl+PgDn` (`Failas > Archyvas > Atverti archyvą`).

Didelė pašto dėžutė perskaitoma vieną kartą, kai ji atveriama; tuo metu rodomas langelis, kurį `Esc` sustabdo.

## Nustatymai

`[plugin_mail] enter_opens_mail` faile `navigator.ini` (iš pradžių įjungtas): išjungus, `Enter` ant `.eml` arba
`.mbox` atveria jį kaip bet kurį kitą failą, jūsų pašto programoje; `Ctrl+PgDn` vis tiek įeina į vidų. Pakeitimas
įsigalioja nuo kito paleidimo.
