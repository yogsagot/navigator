# Orm

Styr en orm runt fältet till maten. Varje tugga gör den en del längre och ger poäng; kör den in i väggen eller i sig
själv är spelet slut. Välj `≡ > Spel > Orm`.

## Att spela

Spelet väntar på den första piltangenten. Sedan fortsätter ormen åt det håll den senast svängdes:

| Tangent | Vad den gör |
|---|---|
| Piltangenterna | Sväng. Två snabba svängar behålls båda, så en snäv U-sväng går; att svänga rakt bakåt ignoreras |
| `Space`, `F3` | Paus, eller fortsätt (en piltangent fortsätter också) |
| `F2` | Nytt: ett nytt spel |
| `F4` | Bästa resultat |
| `F5` | Spelinställningar |
| `Esc` | Stänger fönstret |

Spelet pausar av sig självt när du byter till ett annat fönster. Poängen, ormens längd, hastigheten och det bästa
hittills visas ovanför fältet. Fyll hela fältet så vinner du.

## Poäng

En tugga ger hastigheten i poäng (1 till 9), dubbelt så mycket med väggar på: snabbare och svårare spel ger mer.

## Bästa resultat

De tio bästa spelen sparas, med väggar och utan var för sig. Ett spel som är tillräckligt bra för listan frågar efter
ditt namn.

## Spelinställningar

| Val | Vad det gör |
|---|---|
| Hastighet | 1 (långsammast) till 9 |
| Väggar | På: fältets kant avslutar spelet. Av: ormen kommer ut på andra sidan (och får halva poängen) |

OK startar ett nytt spel. Båda sparas i `navigator.ini` under `[plugin_snake]` (`speed`, `walls`).
