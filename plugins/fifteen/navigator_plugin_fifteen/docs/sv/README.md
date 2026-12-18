# Femtonspel

Pusselspelet med skjutbrickor: numrerade brickor i en kvadrat med en tom ruta, som ska skjutas tillbaka i ordning,
1 uppe till vänster och den tomma rutan nere till höger. Välj `≡ > Spel > Femtonspel`.

## Att spela

- En piltangent skjuter in brickan bredvid den tomma rutan i den: `Left` flyttar brickan till höger om den tomma
  rutan åt vänster.
- Ett klick på valfri bricka i den tomma rutans rad eller kolumn skjuter den och brickorna mellan den och den tomma
  rutan, ett steg var.
- En bricka som redan står på sin plats ritas i en annan färg.

Dragen och tiden visas ovanför brädet. Klockan startar med det första draget och stannar medan du är i ett annat
fönster. Varje blandning går att lösa.

| Tangent | Vad den gör |
|---|---|
| `F2` | Nytt spel |
| `F4` | Bästa resultat |
| `F5` | Spelinställningar |
| `Esc` | Stänger fönstret |

Detsamma finns i fönstrets meny *Spel* och i dess högerklicksmeny.

## Bästa resultat

De tio bästa spelen för varje brädstorlek sparas: de med minst antal drag först, tiden bredvid. Ett spel som är
tillräckligt bra för listan frågar efter ditt namn.

## Spelinställningar

Brädets storlek: 3 × 3 (åtta brickor), 4 × 4 (det klassiska femtonspelet), 5 × 5 eller 6 × 6. OK startar ett nytt
spel med den. Den sparas i `navigator.ini` som `size` under `[plugin_fifteen]`.
