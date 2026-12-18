# Tónlist

Viðbótin music les merki laganna þinna – MP3, FLAC, Ogg, Opus, M4A og fleiri –, sýnir þau á spjöldunum, endurnefnir
lög eftir þeim og breytir þeim.

## Á spjöldunum

Glugginn *Dálkastillingar* (`Alt+K`) býður, fyrir nákvæmu sýnina, *Flytjandi*, *Plata*, *Heiti*, *Lag nr.* (`3/12`) og
*Lengd* (`3:45`), alla óvirka í fyrstu. `Alt+B` (röð) býður *eftir plötu og lagi*: eftir flytjanda plötu, plötu, diski
og lagi, eins og plata er spiluð.

Lögin eru aðeins lesin á meðan einn þessara dálka er sýndur, eða spjaldinu er raðað eftir plötu, svo mappa þar sem þú
notar þá ekki kostar ekkert.

## Endurnefna eftir merkjum

Veldu lög og veldu `Tól > Viðbætur > Tónlistarmerki > Endurnefna eftir merkjum...` (einnig í
`Skrá > Endurnefningartól`). Það opnar fjöl-endurnefnagluggann (`Alt+A`) með merkjum hvers lags sem reiti í
nafnamynstrinu, sem byrjar á `[F:track] - [F:title]`: `track01.mp3` verður `01 - Hells Bells.mp3`. Breyttu mynstrinu
eins og þú vilt:

| Reitur | Hvað hann setur inn |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Flytjandann, flytjanda plötunnar |
| `[F:album]`, `[F:title]`, `[F:genre]` | Plötuna, titil lagsins, tegund þess |
| `[F:track]`, `[F:disc]` | Númer lagsins, tveggja stafa (`03`); númer disksins |
| `[F:year]` | Árið |

`/` í merki (`AC/DC`) verður `_`, og lag án merkis skilur þann reit eftir tóman. Allt sem glugginn gerir er til
staðar: forskoðun hvers nýs nafns, athuganirnar og `Ctrl+Z`.

## Breyta merkjum

`Tól > Viðbætur > Tónlistarmerki > Breyta merkjum...`, eða *Tónlist: breyta merkjum...* í hægrismellivalmynd lags (undir
*Viðbætur*), sýnir titil, flytjanda, plötu, flytjanda plötu, ár, lag, disk og tegund. Þegar mörg lög eru valin sýnir
reitur það sem þau hafa öll, og er tómur þar sem þau eru ólík: aðeins reitirnir sem þú breytir eru skrifaðir, í hvert
valið lag. Ef reitur sem þau höfðu öll er tæmdur er það merki fjarlægt.

Lögin eru skrifuð í sérstökum þræði, með framvinduglugga þegar þau eru mörg. `Skrá > Afturkalla` (`Ctrl+Z`) setur
gömlu merkin aftur.

Viðbótin þarf Python-pakkann `mutagen`; án hans eru skipanirnar gráar og segja frá því.
