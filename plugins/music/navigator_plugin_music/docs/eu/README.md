# Musika

music osagarriak zure abestien etiketak irakurtzen ditu (MP3, FLAC, Ogg, Opus, M4A eta beste batzuk), paneletan erakusten ditu, abestiak haien arabera berrizendatzen ditu eta editatu egiten ditu.

## Paneletan

*Zutabeen ezarpenak* koadroak (`Alt+K`) ikuspegi xehaturako *Artista*, *Albuma*, *Izenburua*, *Pista* (`3/12`) eta *Iraupena* (`3:45`) ditu, hasieran denak desaktibatuta. `Alt+B` teklak (ordena) *albumaren eta pistaren arabera* du: albumaren artistaren, albumaren, diskoaren eta pistaren arabera, albuma entzuten den ordenan.

Abestiak zutabe horietako bat erakusten den bitartean edo panela albumaren arabera ordenatuta dagoen bitartean bakarrik irakurtzen dira; beraz, erabiltzen ez dituzun karpeta batek ez du ezer kostatzen.

## Berrizendatu etiketen arabera

Markatu abestiak eta aukeratu `Tresnak > Osagarriak > Musika-etiketak > Berrizendatu etiketen arabera...` (baita `Fitxategia > Berrizendatze-tresnak` menuan ere). Berrizendatze anitzeko koadroa (`Alt+A`) irekitzen du, abesti bakoitzaren etiketak izen-maskararen eremu gisa dituela, `[F:track] - [F:title]` eredutik hasita: `track01.mp3` `01 - Hells Bells.mp3` bihurtzen da. Aldatu maskara nahi duzun bezala:

| Eremua | Zer jartzen duen |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Artista, albumaren artista |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albuma, abestiaren izenburua, haren generoa |
| `[F:track]`, `[F:disc]` | Pistaren zenbakia, bi digituko zabaleran (`03`); diskoaren zenbakia |
| `[F:year]` | Urtea |

Etiketa bateko `/` bat (`AC/DC`) `_` bihurtzen da, eta etiketa bat ez duen abesti batek eremu hori hutsik uzten du. Koadroak egiten duen guztia hor dago: izen berri bakoitzaren aurrebista, egiaztapenak eta `Ctrl+Z`.

## Editatu etiketak

`Tresnak > Osagarriak > Musika-etiketak > Editatu etiketak...` aukerak, edo abesti baten eskuineko klikeko menuko (*Osagarriak* azpian) *Musika: editatu etiketak...* aukerak, izenburua, artista, albuma, albumaren artista, urtea, pista, diskoa eta generoa erakusten ditu. Hainbat abesti markatuta daudenean, eremu batek guztiek duten balioa erakusten du, eta hutsik geratzen da desberdinak direnean: zuk aldatutako eremuak bakarrik idazten dira, markatutako abesti guztietan. Guztiek zuten eremu bat hustuz gero, etiketa hori kendu egiten da.

Abestiak hari batean idazten dira, aurrerapen-koadro batekin asko direnean. `Fitxategia > Desegin` (`Ctrl+Z`) aukerak etiketa zaharrak itzultzen ditu.

Osagarriak `mutagen` Python paketea behar du; hura gabe komandoak grisez agertzen dira eta hala esaten dute.
