# PDF rīki

PDF rīki strādā ar panelī atlasītajiem PDF failiem: atzīmētajiem vai tam, uz kura ir kursors. Tie atrodas
`Rīki > Spraudņi > PDF rīki`; *Griezt lapas* un *Izvilkt lapas* ir arī PDF faila konteksta izvēlnē (zem *Spraudņi*).

Katrs jaunais fails tiek novietots blakus oriģinālam, tajā pašā direktorijā, un esošs fails nekad netiek pārrakstīts:
aizņemts nosaukums saņem numuru, piemēram, `merged (2).pdf`. Vienīgais izņēmums ir *Griezt lapas* ar *Aizstāt oriģinālu*.
Fails tiek ierakstīts vai nu pilnībā, vai nemaz, un ilga darbība rāda savu gaitu un to var apturēt.

## Apvienot

`Apvienot...` saliek atlasīto PDF failu (divu vai vairāk) lapas citu pēc cita vienā jaunā failā. Lodziņš tos uzskaita
tādā secībā, kādā sekos to lapas: pārvietojiet failu ar *Augšup* un *Lejup* un dodiet jaunajam failam nosaukumu (sākumā
`merged.pdf`).

## Sadalīt lapās

Katra atlasītā PDF katra lapa kļūst par atsevišķu failu: no `report.pdf` rodas `report-001.pdf`, `report-002.pdf` un
tā tālāk.

## Izvilkt lapas

Jautā, kuras lapas, un tad ieraksta tās norādītajā secībā jaunā failā, kas nosaukts pēc tām: `report-p1-3,5.pdf`. Lapas
norāda kā drukāšanas dialogā: `1-3, 5, 8-` ir lapas no 1. līdz 3., 5. lapa un lapas no 8. līdz beigām; `3,1` novieto 3.
lapu pirms 1. lapas.

## Griezt lapas

Jautā, kuras lapas (sākumā visas) un uz kuru pusi: 90 grādi pulksteņrādītāja virzienā, 180 grādi vai 90 grādi pretēji
pulksteņrādītājam. Rezultāts nonāk `report-rotated.pdf` vai, ar *Aizstāt oriģinālu*, pāri pašam failam.

## Šifrēt un atšifrēt

`Šifrēt...` divreiz prasa paroli un ieraksta `report-encrypted.pdf`, kas, to atverot, prasa šo paroli. Tas izmanto
AES-256, ja ir instalēta Python pakotne `cryptography`; bez tās tiek izmantots vājākais RC4, un jums par to tiek
paziņots.

`Atšifrēt...` prasa atlasīto šifrēto PDF failu paroli un ieraksta `report-decrypted.pdf` bez paroles.

PDF failu, kam vajadzīga parole, nevar apvienot, sadalīt, no tā izvilkt lapas vai to griezt: vispirms to atšifrējiet.
