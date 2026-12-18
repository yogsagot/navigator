# PDF-verktøy

PDF-verktøyene arbeider med PDF-filene som er valgt i panelet: de merkede, eller den under markøren. De ligger under
`Verktøy > Utvidelser > PDF-verktøy`; *Roter sider* og *Trekk ut sider* finnes også i høyreklikkmenyen til en PDF
(under *Utvidelser*).

Hver ny fil havner ved siden av originalen, i samme mappe, og en eksisterende fil blir aldri overskrevet: et navn som
er tatt, får et nummer, som i `merged (2).pdf`. Det eneste unntaket er *Roter sider* med *Erstatt originalen*. En fil
skrives hel eller ikke i det hele tatt, og en lang operasjon viser fremdriften og kan stoppes.

## Slå sammen

`Slå sammen...` legger sidene i de valgte PDF-ene (to eller flere) etter hverandre i en ny fil. Dialogboksen viser dem
i den rekkefølgen sidene deres kommer i: flytt en med *Flytt opp* og *Flytt ned*, og gi den nye filen et navn
(`merged.pdf` til å begynne med).

## Del opp i sider

Hver side i hver valgt PDF blir en egen fil: `report.pdf` gir `report-001.pdf`, `report-002.pdf` og så videre.

## Trekk ut sider

Spør hvilke sider, og skriver dem deretter, i den rekkefølgen de er skrevet, til en ny fil oppkalt etter dem:
`report-p1-3,5.pdf`. Sider skrives som i en utskriftsdialog: `1-3, 5, 8-` er side 1 til 3, side 5 og side 8 til
slutten; `3,1` setter side 3 foran side 1.

## Roter sider

Spør hvilke sider (alle til å begynne med) og hvilken vei: 90 grader med klokken, 180 grader eller 90 grader mot
klokken. Resultatet havner i `report-rotated.pdf`, eller, med *Erstatt originalen*, over selve filen.

## Krypter og dekrypter

`Krypter...` ber om et passord to ganger og skriver `report-encrypted.pdf`, som ber om det passordet når den åpnes.
Den bruker AES-256 når Python-pakken `cryptography` er installert; uten den brukes den svakere RC4, og du får beskjed
om det.

`Dekrypter...` ber om passordet til de valgte krypterte PDF-ene og skriver `report-decrypted.pdf` uten passord.

En PDF som krever passord, kan ikke slås sammen, deles opp, få sider trukket ut eller roteres: dekrypter den først.
