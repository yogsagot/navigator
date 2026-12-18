# Čūska

Vadiet čūsku pa lauku līdz tās barībai. Katrs kumoss padara to par vienu garāku un dod punktus; ietriecoties sienā vai
pašai sevī, spēle beidzas. Izvēlieties `≡ > Spēles > Čūska`.

## Spēlēšana

Spēle gaida pirmo bultiņas taustiņu. Pēc tam čūska turpina iet tajā virzienā, kurā tā pēdējo reizi pagriezta:

| Taustiņš | Ko tas dara |
|---|---|
| Bultiņas | Pagriež. Divi ātri pagriezieni tiek saglabāti abi, tāpēc izdodas šaurs apgrieziens; pagrieziens tieši atpakaļ tiek ignorēts |
| `Space`, `F3` | Pauze vai turpināt (bultiņa arī turpina) |
| `F2` | Jauna spēle |
| `F4` | Labākie rezultāti |
| `F5` | Iestatīšana |
| `Esc` | Aizver logu |

Spēle pati apstājas uz pauzi ikreiz, kad pārslēdzaties uz citu logu. Virs lauka redzami punkti, čūskas garums, ātrums
un līdz šim labākais rezultāts. Aizpildiet visu lauku, un jūs uzvarat.

## Punkti

Kumoss dod tik punktu, cik ir ātrums (no 1 līdz 9), ar ieslēgtām sienām divreiz vairāk: ātrākas un grūtākas spēles dod
vairāk punktu.

## Labākie rezultāti

Tiek glabātas desmit labākās spēles, atsevišķi ar sienām un bez tām. Spēle, kas ir pietiekami laba sarakstam, prasa
jūsu vārdu.

## Iestatīšana

| Izvēle | Ko tas dara |
|---|---|
| Ātrums | No 1 (lēnākais) līdz 9 |
| Sienas | Ieslēgtas: lauka mala beidz spēli. Izslēgtas: čūska iznāk otrā pusē (un iegūst pusi punktu) |

OK sāk jaunu spēli. Abi tiek glabāti `navigator.ini` sadaļā `[plugin_snake]` (`speed`, `walls`).
