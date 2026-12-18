# Soitin

player-laajennus soittaa musiikkia taustalla työskennellessäsi: valitse paneelista kappaleita tai kokonaisia
hakemistoja ja soita ne, ja pieni ikkuna näyttää jonon. Se käyttää ohjelmaa [mpv](https://mpv.io), jonka on oltava
asennettuna (paketti `mpv`); ilman sitä komennot ovat harmaina ja kertovat sen.

## Soittaminen

`Työkalut > Laajennukset > Mediasoitin` tai äänitiedoston tai hakemiston hiiren oikean painikkeen valikko (kohdassa
*Laajennukset*):

| Komento | Mitä se tekee |
|---|---|
| *Toista valitut* | Soittaa valitut tiedostot (tai kohdistimen alla olevan) heti jonossa olleiden sijaan |
| *Lisää jonoon* | Lisää ne jonossa olevien perään; soittaa ne, jos mitään ei soi |
| *Näytä soitin* | Avaa jonon ikkunan |
| *Pysäytä* | Lopettaa soiton ja tyhjentää jonon |

Hakemisto soitetaan kokonaan, kaikkine sisältöineen. Soittolistat (`.m3u`, `.pls`, `.cue`) soitetaan sellaisina
listoina kuin ne ovat.

## Soitin-ikkuna

Ikkuna näyttää, mikä soi, kuinka pitkällä se on, äänenvoimakkuuden ja jonon (`▶` merkitsee soivaa kappaletta). Kun
suljet sen, musiikki jatkaa soimista; *Näytä soitin* avaa sen uudelleen. Sen näppäimet:

| Näppäin | Mitä se tekee |
|---|---|
| `Space` | Tauko tai soiton jatkaminen |
| `Enter` | Soittaa kohdistimen alla olevan kappaleen |
| `Ctrl+Right` / `Ctrl+Left` | Seuraava / edellinen kappale |
| `Right` / `Left` | Siirtyy eteen / taakse (5 sekuntia) |
| `Gray +` / `Gray -` | Äänenvoimakkuus ylös / alas |
| `Ins` | Lisää paneelin valinnan jonoon |
| `Del` | Poistaa kohdistimen alla olevan kappaleen jonosta |

Samat ovat ikkunan *Soitin*-valikossa, ja ne voi sitoa uudelleen kohdassa
`Valinnat > Määritykset > Näppäinsidokset`.

## Kun Navigator suljetaan

Musiikki pysähtyy. Kun `stop_on_exit` on pois päältä, se soi edelleen, ja seuraava Navigator jatkaa samaa jonoa.

## Asetukset

Tiedostossa `navigator.ini`, osiossa `[plugin_player]`:

| Asetus | Mitä se tekee |
|---|---|
| `enter_plays` | `Enter` äänitiedoston kohdalla soittaa sen sen sijaan, mitä `extensions.ini` sanoo (aluksi pois päältä) |
| `stop_on_exit` | Musiikki pysähtyy, kun Navigator suljetaan (aluksi päällä) |
| `mpv_options` | Millä valitsimilla mpv käynnistetään (aluksi `--no-video`: vain ääni) |
| `seek_seconds` | Kuinka pitkälle `Left` ja `Right` siirtävät (5) |
