# Hvelfingar

Hvelfingaviðbótin opnar dulkóðaðar hvelfingar í spjaldi: þú gefur upp lykilorðið, og spjaldið sýnir skrárnar inni í
henni, afkóðaðar, til að vinna með eins og hverja aðra möppu. Að læsa hvelfingunni lokar henni aftur.

| Tegund | Hvað hvelfing er | Hvað þarf |
|---|---|---|
| gocryptfs | Mappa sem geymir `gocryptfs.conf` | `gocryptfs` og FUSE |
| CryFS | Mappa sem geymir `cryfs.config` | `cryfs` og FUSE |
| VeraCrypt | Drifskrá, `.hc` (eða `.tc` frá TrueCrypt) | `veracrypt`, og heimild til að tengja (hún er beðin um í gegnum sudo) |

Tegund sem hefur ekki forritið sitt uppsett segir hvað þarf að setja upp.

## Opnun

- `Enter` á `gocryptfs.conf` eða `cryfs.config` hvelfingar, eða á VeraCrypt-drifi.
- `Diskur > Viðbætur > Dulkóðaðar hvelfingar > Opna hvelfingu...`: hvelfingin undir bendlinum, eða hvelfingarmappan
  sem spjaldið er í.
- *Opna hvelfingu...* í hægrismellivalmynd hvelfingar (undir *Viðbætur*).

Spurt er um lykilorðið í glugga (aftur, ef það var rangt) og því er komið til tólsins í trúnaði: það birtist aldrei á
skipanalínu sem aðrir notendur gætu séð. Hvelfingin er opnuð í einkamöppu Navigator, og spjaldið fer þangað. Opnar
hvelfingar eru taldar upp í `Alt+F1`/`Alt+F2`-listanum.

## Læsing

`Diskur > Viðbætur > Dulkóðaðar hvelfingar > Læsa hvelfingu` læsir hvelfingunni sem spjaldið er í (eða spyr hverri,
þegar nokkrar eru opnar), og *Læsa öllum* læsir þeim öllum. Hvert spjald inni í henni fer fyrst aftur í möppuna sem
hvelfingin er í, svo að ekkert haldi henni opinni; hvelfing sem er enn upptekin í smástund er reynd aftur.

Þegar Navigator hættir eru hvelfingarnar sem hann opnaði læstar. Hvelfing sem lota sem endaði ekki eðlilega skildi eftir
opna er tekin til í næstu ræsingu.

## Stillingar

Í `navigator.ini`, undir `[plugin_vaults]`:

| Stilling | Hvað hún gerir |
|---|---|
| `enter_opens_vault` | `Enter` á stillingaskrá eða drifi hvelfingar opnar hvelfinguna (á í byrjun); af opnar `Enter` hana eins og hverja aðra skrá |
| `lock_on_exit` | Læsir opnu hvelfingunum þegar Navigator hættir (á í byrjun) |
