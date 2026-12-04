# Makrot

Navigatorissa on kahdenlaisia makroja: näppäinmakrot, jotka tallennetaan ja toistetaan missä tahansa, sekä tiedostoon
kirjoitetut makrot muokkainta varten.

## Näppäinmakrot

Näppäinmakro on tallenne siitä, mitä kirjoitat. Makroja on yhdeksän, numeroituina 1-9, ja ne säilyvät istunnosta
toiseen.

| Näppäin | Mitä tekee |
|---|---|
| `Ctrl+J` `R` `1`-`9` | Aloittaa tallennuksen kyseiseen makroon |
| `Ctrl+J` `R` ja mikä tahansa numero tallennuksen aikana | Lopettaa tallennuksen |
| `Ctrl+J` `1`-`9` | Toistaa kyseisen makron |

Paina näppäimet peräkkäin: `Ctrl+J`, sitten `R`, sitten numero. Makroa tallennettaessa kellon vieressä näkyy
`>MACRO<`.

Kaikki, mitä kirjoitat, tallentuu, samoin se, minkä liität, missä tahansa ikkunassa tai valintaikkunassa.
Tallennusta ei voi aloittaa eikä lopettaa valintaikkunan ollessa auki, joten avaa ikkuna tallennuksen aloittamisen
jälkeen ja sulje se ennen sen lopettamista.

Kun konsolissa tai komentoikkunassa on ohjelma käynnissä, `Ctrl+J` menee ohjelmalle.

## Muokkaimen makrot

Muokkaimen makro on nimetty luettelo muokkaimen komennoista. `Ctrl+J` `0` [muokkaimessa](editor.md) luettelee
muokattavan tiedoston makrot ja toistaa valitsemasi.

Makrot ovat tiedostossa `macros.ini`, jonka avaa *Valinnat > Määritykset > Muokkaa makrotiedostoa*. Osio nimeää
tiedostot, joille sen makrot ovat, maskeilla, jotka erotetaan merkillä `;`. Osio `[*]` koskee kaikkia tiedostoja.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Jokainen makron rivi on jokin näistä:

| Rivi | Mitä tekee |
|---|---|
| `PRINT 'text', n` | Kirjoittaa tekstin `n` kertaa; `n` voi jättää pois |
| `GOTOXY x, y` | Siirtää kohdistimen rivin `y` sarakkeeseen `x`, molemmat lasketaan nollasta |
| `GOTOX x`, `GOTOY y` | Siirtää vain sarakkeeseen tai vain riville |
| `MARK n`, `GOTO n` | Asettaa merkin `n` (1-9) tai siirtyy siihen |
| `Command, n` | Suorittaa muokkaimen komennon `n` kertaa |

`PRINT`-rivillä teksti kirjoitetaan yksinkertaisissa lainausmerkeissä, ja `''` niiden sisällä on lainausmerkki.
Lainausmerkkien ulkopuolella `^M` on ohjausmerkki, tässä `Enter`, ja `#13` on koodinsa mukaan annettu merkki.

Komento kirjoitetaan DOS Navigatorin antamalla nimellä, kuten `WordLeft`, `MoveUp` tai `DelChar`, tai sen nimellä
tiedostossa `keybindings.ini`, kuten `word_left`. Tuntematon nimi ohitetaan, ja sinulle kerrotaan, mikä se oli.

Merkillä `;` alkava rivi on kommentti.
