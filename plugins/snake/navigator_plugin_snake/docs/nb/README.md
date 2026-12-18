# Slange

Styr en slange rundt på et felt fram til maten. Hver matbit gjør den ett ledd lengre og gir poeng; kjører den inn i veggen eller i seg selv, er spillet slutt. Velg `≡ > Spill > Slange`.

## Spille

Spillet venter på den første piltasten. Deretter fortsetter slangen i den retningen den sist ble snudd:

| Tast | Hva den gjør |
|---|---|
| Piltaster | Svinger. To raske svinger tas begge vare på, så en krapp U-sving går; å snu rett tilbake blir ignorert |
| `Space`, `F3` | Pause, eller fortsett (en piltast fortsetter også) |
| `F2` | Nytt spill |
| `F4` | Beste resultater |
| `F5` | Oppsett |
| `Esc` | Lukker vinduet |

Spillet tar pause av seg selv hver gang du bytter til et annet vindu. Poengene, slangens lengde, hastigheten og den beste poengsummen hittil vises over feltet. Fyller du hele feltet, vinner du.

## Poeng

En matbit gir like mange poeng som hastigheten (1 til 9), dobbelt så mange med vegger på: raskere og vanskeligere spill gir flere poeng.

## Beste resultater

De ti beste spillene tas vare på, med og uten vegger hver for seg. Et spill som er godt nok for listen, spør etter navnet ditt.

## Oppsett

| Valg | Hva det gjør |
|---|---|
| Hastighet | 1 (tregest) til 9 |
| Vegger | På: kanten av feltet avslutter spillet. Av: slangen kommer ut på motsatt side (og får halve poengene) |

OK starter et nytt spill. Begge lagres i `navigator.ini` under `[plugin_snake]` (`speed`, `walls`).
