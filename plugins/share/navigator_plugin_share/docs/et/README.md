# Veebijagamine

Veebijagamise plugin saadab faile telefoni, tahvelarvutisse või teise arvutisse samas võrgus, ilma kaablite, pilve ja rakendusteta: Navigator pakub faile ajutisel veebilehel ja teine seade avab selle QR-koodi skannides.

## Jagamine

Valige failid (ja kataloogid) ning valige `Tööriistad > Pluginad > Veebijagamine...` või paremklõpsumenüüst *Jaga võrgus...* (all *Pluginad*). Avaneb aken, milles on:

- QR-kood: skannige see telefoni kaameraga, et leht avada;
- aadress, mida teise arvuti brauserisse sisestada (nupp *Kopeeri aadress* paneb selle lõikelauale);
- mitu korda on midagi alla laaditud, pealkirjas ja aadressi kõrval.

Leht loetleb, mida jagatakse: iga faili allalaadimiseks, iga kataloogi selle sisu zip-failina ning, kui neid on rohkem kui üks, kõike ühe zip-failina. Jagamise lõpetamiseks sulgege aken või vajutage nuppu *Lõpeta jagamine*; see lõpeb ka siis, kui Navigator suletakse. Jagamise ajal saate Navigatoris edasi töötada.

## Mida on turvalisuse kohta hea teada

- Aadressis on juhuslik kood. Seade, millel seda pole – või millel on vale kood –, saab vastuseks *not found* ja midagi muud ei pakuta kunagi: ainult seda, mille valisite, mitte kunagi arvuti teisi faile. Jagatud kataloogis olev link, mis viib sellest välja, jäetakse kataloogi zip-failist välja.
- Jagamine toimub ainult kohtvõrgus ja kestab ainult seni, kuni selle aken on avatud.
- Leht on tavaline HTTP, mitte HTTPS: igaüks samas võrgus, kes aadressi näeb, võiks failid alla laadida. Kasutage seda võrgus, mida usaldate (kodus, mitte kohviku Wi-Fis).
- Selle arvuti tulemüür võib teisi seadmeid takistada: lubage aadressis näidatud port või määrake kindel port (vt allpool) ja lubage see.

## Failide vastuvõtmine

Kui `allow_upload` on sees, on lehel ka *Send files here* (Saada failid siia): telefonist saadetud failid jõuavad paneeli kataloogi oma nimedega (nummerdatuna, kui nimi on juba võetud), igaüks mitte suurem kui piirang. Alguses väljas.

## Seaded

Failis `navigator.ini`, jaotises `[plugin_share]`:

| Seade | Mida see teeb |
|---|---|
| `allow_upload` | Leht võtab vastu sellele saadetud faile (alguses väljas) |
| `max_upload_mib` | Suurim fail, mida saab saata, MiB-des (2048) |
| `address` | Aadress, millel jagada; tühjana selle arvuti aadress kohtvõrgus |
| `port` | Port; 0 (alguses) tähendab mis tahes vaba porti |

QR-kood vajab Pythoni paketti `segno`; ilma selleta näitab aken ainult aadressi.
