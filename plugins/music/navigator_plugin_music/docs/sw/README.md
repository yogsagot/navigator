# Muziki

Programu-jalizi ya music husoma lebo za nyimbo zako (MP3, FLAC, Ogg, Opus, M4A na nyinginezo), huzionyesha kwenye
paneli, hubadilisha majina ya nyimbo kwa kuzitumia, na huzihariri.

## Kwenye paneli

Kisanduku cha *Usanidi wa safu wima* (`Alt+K`) kina, kwa mwonekano wa kina, *Msanii*, *Albamu*, *Kichwa*, *Wimbo*
(`3/12`) na *Urefu* (`3:45`), zote zimezimwa mwanzoni. `Alt+B` (mpangilio wa kupanga) ina *kwa albamu na wimbo*: kwa
msanii wa albamu, albamu, diski na wimbo, jinsi albamu inavyochezwa.

Nyimbo husomwa tu wakati mojawapo ya safu wima hizi inaonyeshwa, au paneli imepangwa kwa albamu, kwa hivyo folda
ambayo huzitumii haigharimu chochote.

## Badilisha jina kwa lebo

Chagua nyimbo kisha uchague `Vifaa > Programu-jalizi > Lebo za muziki > Badilisha jina kwa lebo...` (pia iko katika
`Faili > Zana za kubadilisha jina`). Hufungua kisanduku cha kubadilisha majina mengi (`Alt+A`), ambapo lebo za kila
wimbo ni sehemu za kiolezo cha jina, kuanzia na `[F:track] - [F:title]`: `track01.mp3` inakuwa
`01 - Hells Bells.mp3`. Badilisha kiolezo upendavyo:

| Sehemu | Inachoweka |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Msanii, msanii wa albamu |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albamu, kichwa cha wimbo, aina yake ya muziki |
| `[F:track]`, `[F:disc]` | Namba ya wimbo, kwa tarakimu mbili (`03`); namba ya diski |
| `[F:year]` | Mwaka |

`/` katika lebo (`AC/DC`) inakuwa `_`, na wimbo usio na lebo huiacha sehemu hiyo tupu. Kila kitu ambacho kisanduku
hufanya kipo: onyesho la kila jina jipya, ukaguzi, na `Ctrl+Z`.

## Hariri lebo

`Vifaa > Programu-jalizi > Lebo za muziki > Hariri lebo...`, au *Muziki: hariri lebo...* katika menyu ya kubofya kulia
ya wimbo (chini ya *Programu-jalizi*), huonyesha kichwa, msanii, albamu, msanii wa albamu, mwaka, wimbo, diski na aina
ya muziki. Nyimbo kadhaa zikiwa zimechaguliwa, sehemu huonyesha kile ambacho zote zinacho, na huwa tupu pale
zinapotofautiana: sehemu unazobadilisha tu ndizo huandikwa, kwa kila wimbo uliochaguliwa. Kufuta sehemu ambayo zote
zilikuwa nayo huiondoa lebo hiyo.

Nyimbo huandikwa kwenye uzi tofauti, pamoja na kisanduku cha maendeleo zikiwa nyingi. `Faili > Tendua` (`Ctrl+Z`)
hurudisha lebo za zamani.

Programu-jalizi inahitaji kifurushi cha Python `mutagen`; bila hicho amri zimefifia na zinasema hivyo.
