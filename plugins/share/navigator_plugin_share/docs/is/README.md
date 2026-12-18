# Vefdeiling

Vefdeilingarviðbótin sendir skrár í síma, spjaldtölvu eða aðra tölvu á sama neti, án snúra, skýs eða forrita:
Navigator býður skrárnar fram á tímabundinni vefsíðu og hitt tækið opnar hana með því að skanna QR-kóða.

## Deiling

Veldu skrár (og möppur) og veldu `Tól > Viðbætur > Deila á vefnum...`, eða *Deila á netinu...* í hægrismellivalmyndinni
(undir *Viðbætur*). Gluggi opnast með:

- QR-kóða: skannaðu hann með myndavél símans til að opna síðuna;
- vistfanginu, til að slá inn í vafra annarrar tölvu (*Afrita vistfang* setur það á klippiborðið);
- hversu oft eitthvað hefur verið sótt, í titlinum og við hlið vistfangsins.

Síðan sýnir hvað er deilt: hverja skrá til niðurhals, hverja möppu sem zip með innihaldi hennar og, ef þau eru fleiri
en eitt, allt saman sem eitt zip. Lokaðu glugganum, eða ýttu á *Hætta að deila*, til að ljúka deilingunni; henni lýkur
líka þegar Navigator hættir. Þú getur haldið áfram að vinna í Navigator á meðan deilt er.

## Það sem gott er að vita um öryggið

- Vistfangið inniheldur slembikóða. Tæki án hans (eða með rangan kóða) fær *not found*, og ekkert annað er nokkurn
  tíma boðið fram: aðeins það sem þú valdir, aldrei aðrar skrár tölvunnar. Tengill inni í deildri möppu sem vísar út
  úr henni er skilinn eftir utan zip-skrár hennar.
- Deilingin er aðeins á staðarnetinu og varir aðeins á meðan glugginn hennar er opinn.
- Síðan er venjulegt HTTP, ekki HTTPS: hver sem er á sama neti sem sér vistfangið gæti sótt skrárnar. Notaðu hana á
  neti sem þú treystir (heima, ekki á Wi-Fi kaffihúss).
- Eldveggur á þessari tölvu getur haldið öðrum tækjum úti: leyfðu gáttina sem sést í vistfanginu, eða stilltu fasta
  gátt (sjá neðar) og leyfðu hana.

## Að taka við skrám

Þegar `allow_upload` er á hefur síðan einnig *Send files here* (sendu skrár hingað): skrár sem sendar eru úr símanum
lenda í möppu spjaldsins, undir eigin nöfnum (númeraðar ef nafnið er þegar í notkun), hver ekki stærri en hámarkið.
Af í byrjun.

## Stillingar

Í `navigator.ini`, undir `[plugin_share]`:

| Stilling | Hvað hún gerir |
|---|---|
| `allow_upload` | Síðan tekur við skrám sem sendar eru til hennar (af í byrjun) |
| `max_upload_mib` | Stærsta skrá sem má senda, í MiB (2048) |
| `address` | Vistfangið sem deilt er á; autt: vistfang þessarar tölvu á staðarnetinu |
| `port` | Gáttin; 0 (í byrjun): hvaða laus gátt sem er |

QR-kóðinn þarf Python-pakkann `segno`; án hans sýnir glugginn aðeins vistfangið.
