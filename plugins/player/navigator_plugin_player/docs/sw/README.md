# Kicheza

Programu-jalizi ya player hucheza muziki chinichini unapofanya kazi: chagua nyimbo au saraka nzima kwenye paneli na
uzicheze, na dirisha dogo huonyesha foleni. Hutumia [mpv](https://mpv.io), ambayo lazima iwe imesakinishwa (kifurushi
`mpv`); bila hiyo amri huwa kijivu na husema sababu.

## Kucheza

`Vifaa > Programu-jalizi > Cheza foleni`, au menyu ya kubofya kulia (chini ya *Programu-jalizi*) ya faili ya sauti au
saraka:

| Amri | Inachofanya |
|---|---|
| *Cheza vilivyochaguliwa* | Hucheza faili zilizochaguliwa (au ile iliyo chini ya kishale) sasa hivi, badala ya kilichokuwa kwenye foleni |
| *Ongeza kwenye foleni* | Huziongeza baada ya kilicho kwenye foleni; huzicheza ikiwa hakuna kinachocheza |
| *Onyesha kicheza* | Hufungua dirisha la foleni |
| *Simamisha* | Husimamisha uchezaji na kuondoa vyote kwenye foleni |

Saraka huchezwa yote, pamoja na kila kilicho ndani yake. Orodha za kucheza (`.m3u`, `.pls`, `.cue`) huchezwa kama
orodha zilivyo.

## Dirisha la Kicheza

Dirisha huonyesha kinachocheza, kimefika wapi, sauti, na foleni (`▶` huweka alama kwenye wimbo unaocheza). Ukilifunga,
muziki huendelea kucheza; *Onyesha kicheza* hulifungua tena. Vitufe vyake:

| Kitufe | Kinachofanya |
|---|---|
| `Space` | Sitisha, au cheza tena |
| `Enter` | Hucheza wimbo ulio chini ya kishale |
| `Ctrl+Right` / `Ctrl+Left` | Wimbo unaofuata / uliotangulia |
| `Right` / `Left` | Ruka mbele / nyuma (sekunde 5) |
| `Gray +` / `Gray -` | Ongeza / punguza sauti |
| `Ins` | Huongeza uteuzi wa paneli kwenye foleni |
| `Del` | Huondoa kwenye foleni wimbo ulio chini ya kishale |

Hizo hizo zimo kwenye menyu ya dirisha *Kicheza*, na zinaweza kufungwa upya katika `Chaguo > Usanidi > Njia za mkato`.

## Navigator inapofungwa

Muziki husimama. `stop_on_exit` ikiwa imezimwa, huendelea kucheza, na Navigator inayofuata huichukua foleni ile ile.

## Mipangilio

Katika `navigator.ini`, chini ya `[plugin_player]`:

| Mpangilio | Kinachofanya |
|---|---|
| `enter_plays` | `Enter` kwenye faili ya sauti huicheza, badala ya kile `extensions.ini` inachosema (imezimwa mwanzoni) |
| `stop_on_exit` | Muziki husimama Navigator inapofungwa (imewashwa mwanzoni) |
| `mpv_options` | Kile mpv inachoanzishwa nacho (`--no-video` mwanzoni: sauti tu) |
| `seek_seconds` | `Left` na `Right` huruka umbali gani (5) |
