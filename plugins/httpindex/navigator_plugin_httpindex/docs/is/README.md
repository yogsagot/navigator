# HTTP-möppur

HTTP-möppuviðbótin opnar möppulista vefþjóns í spjaldi: síðurnar sem Apache, nginx, lighttpd, Caddy eða `python -m http.server` búa til úr möppu, svo sem spegill dreifingar, niðurhal byggingarþjóns eða sameiginleg mappa samstarfsmanns. Skrár hennar eru listaðar eins og skrár möppu. `F3` skoðar eina, `F5` afritar skrár út í hitt spjaldið og `Enter` fer inn í möppu.

## Opnun

- `Tól > Tenging > HTTP-mappa...`, eða *HTTP-mappa...* undir *Tenging* í lista `Alt+F1`/`Alt+F2`: sláðu inn
  vistfangið, svo sem `https://mirror.example.org/pub/`.
- Á skipanalínunni við ræsingu: `nav https://mirror.example.org/pub/`.

`Alt+H` (*Aftengja*) lokar henni, eins og hverri tengingu.

## Hvað er sýnt

Nöfnin koma úr tenglum síðunnar: hver tengill á eitthvað í þeirri möppu er færsla, og sá sem endar á `/` er mappa. Tenglar annað, röðunartenglar síðunnar og yfirmappa hennar eru skilin útundan. Tími og stærð eru það sem síðan sýnir. Margir netþjónar námunda stærðina (`12K`), svo stærðirnar í spjaldinu geta verið áætlaðar; stærðin sem er notuð við skoðun eða afritun er nákvæm stærð netþjónsins.

`F3` les stóra skrá hluta fyrir hluta þegar netþjónninn leyfir það, svo stór skrá opnast strax. Annars er skráin sótt í heilu lagi fyrst. Ekkert er hægt að skrifa: afritun inn í spjaldið, eyðing, endurnefning og gerð mappa eru grá.

## Lykilorð

Netþjónn sem biður um lykilorð þarf notandanafn í vistfanginu: `https://ann@files.example.org/private/`. Navigator biður þá um lykilorðið, og *Vista í lyklakippu* geymir það í lyklakippu skjáborðsins. Það er aðeins sent þeim netþjóni og ekki látið ganga áfram þangað sem netþjónninn vísar áfram.

Notaðu frekar `https://`-vistföng fyrir allt sem þarf lykilorð: um `http://` fer lykilorðið ódulkóðað.
