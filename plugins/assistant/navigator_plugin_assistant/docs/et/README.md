# Assistent

Assistant-plugin palub Claude'il, Anthropicu tehisintellekti mudelil, selgitada faile, kirjutada teie kirjelduse järgi shellikäsk ja kirjutada commit'i teateid. See saadab midagi ainult siis, kui valite ühe selle käskudest, ning ütleb enne seansi esimest päringut, mida see saadab.

Vajate Anthropicu API võtit, mille saate Claude Console'ist (`console.anthropic.com`). Määrake see menüüs `Valikud > Seaded > Assistent` nupuga *API võti...* või keskkonnamuutujas `ANTHROPIC_API_KEY`. Kui Anthropicu käsureatööriist on sisse logitud (`ant auth login`), kasutatakse seda, kui võtit pole määratud. Päringute eest esitatakse arve võtme kontole.

## Käsud

| Käsk | Kus | Mida see teeb |
|---|---|---|
| *Selgita seda faili* | `Tööriistad > Pluginad > Assistent`, faili kontekstimenüü (jaotises *Pluginad*) | Saadab kursori all oleva faili ja avab Claude'i selgituse vaaturis: mis fail see on, kuidas see on üles ehitatud, mis selles silma paistab |
| *Võta see fail kokku* | Samad | Faili sisu paari lausega ja selle peamised punktid |
| *Käsk kirjelduse järgi...* | `Tööriistad > Pluginad > Assistent` | Küsib, mida käsk peab tegema, ja paneb Claude'i kirjutatud käsu käsureale koos märkusega, mis ütleb, mida see teeb. **Seda ei käivitata**: lugege see läbi, muutke vajaduse korral ja vajutage `Enter` ise |
| *Soovita teadet (Assistent)...* | Git-plugina Commit'i aken, menüü `Git` | Saadab indeksis oleva (`git diff --cached`) ja paneb Claude'i kirjutatud teate teate reale. Muutke seda enne commit'i tegemist |

Vastused käskudele *Selgita* ja *Võta kokku* on Markdowni lehed, mida hoitakse Navigatori vahemälu kataloogis, nii et saate need uuesti avada menüüst `Failide vaatamise ajalugu`.

## Mida saadetakse

- *Selgita* ja *Võta kokku*: faili nimi ja selle tekst. Seadetes määratud piirist (alguses 256 KiB) suurema faili kohta küsitakse: võite saata selle esimese osa või mitte midagi. Binaarfaile ei saadeta.
- *Käsk kirjelduse järgi*: see, mida te sisestasite, aktiivse paneeli kataloogi tee, teie shelli ja operatsioonisüsteemi nimi. Mitte ühtegi failinime ega faili sisu.
- *Soovita teadet*: indeksis olevad muudatused, kuni sama piirini.

Iga Navigatori seansi esimene päring küsib enne saatmist ja nimetab, mida saadetakse ning millist mudelit kasutatakse. Midagi ei saadeta, kui Navigator käivitub, kui kataloogi loetletakse või kui vaatate faili.

Kui mudel keeldub vastamast, öeldakse teile seda. Opuse ja Sonnetiga kannab päring Anthropicu serveripoolset varulahendust: kui üks mudel keeldub turvalisuse põhjustel, vastab tema asemel teine, Anthropicu valitud mudel, sama päringu piires.

## Seaded

`Valikud > Seaded > Assistent`:

| Seade | Mida see teeb |
|---|---|
| *Mudel* | Claude Opus 5.5 (kõige võimekam, alguses), Sonnet 5.5 (kiirem, poole hinnaga) või Haiku 5.5 (kõige kiirem ja odavam) |
| *Pingutus* | Kui palju mudel enne vastamist mõtleb. Alguses *Keskmine*; *Kõrge* on aeglasem ja maksab rohkem, *Madal* on kiirem |
| *Failist saadetakse kuni* | Piir KiB-des, millest suurema faili kohta küsitakse |
| *Küsi enne seansi esimest päringut* | Väljas: midagi ei küsita, kui fail pole liiga suur |
| *API võti...* | Määrab võtme, mida hoitakse töölaua võtmerõngas, kui *Salvesta võtmerõngasse* on märgitud, muidu failis `navigator.ini` lihttekstina. Tühi võti eemaldab selle. Kõrval olev rida ütleb, kust kasutusel olev võti pärineb |
