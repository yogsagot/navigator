# Notandavalmyndin og skráartengingar

## Notandavalmyndin

`F2` opnar valmynd með þínum eigin skipunum. Navigator leitar að skrá sem heitir `.navigator-menu.ini` í möppu
spjaldsins og í hverri möppu fyrir ofan hana; það er *staðbundna* valmyndin. Ef engin er til notar hann þá
*víðtæku*, `menu.ini` í stillingamöppu Navigator.

![Notandavalmyndin sem fylgir Navigator: fjórar skipanir og fimm undirvalmyndir](shots/user-menu.svg)

Í valmyndinni skiptir `F2` á milli staðbundnu og víðtæku valmyndarinnar og `F4` opnar þá sem er sýnd í ritlinum.
*Valkostir > Víðtæk valmynd* og *Staðbundin valmynd* breyta þeim líka.

### Valmynd skrifuð

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` er atriði. Inndregnar línur undir því eru fleiri skipanir fyrir sama atriðið.
- `[Name]` byrjar undirvalmynd og `[Name/Inner]` eina innan hennar.
- Lína með aðeins `-` er skiljulína.
- `~` á undan staf gerir hann að flýtilykli atriðisins. Fyrirsögn sem byrjar á `F1` til `F12` og bili er valin
  með þeim lykli.

Þetta stendur fyrir skrána undir bendlinum í virka spjaldinu:

| Þú skrifar | Það verður |
|---|---|
| `!` | Nafnið án endingar |
| `.!` | Endingin, með punktinum |
| `!.!` | Allt nafnið |
| `!\` | Mappan, endar á `/` |
| `!/` | Mappan, án lokaskástriksins `/` |
| `!!` | Eitt `!` |

Hið sama með `$` í stað `!` stendur fyrir skrána í hinu spjaldinu, svo skrifaðu `$$` fyrir þitt eigið `$`. `%1` er skrá sem
telur upp merkt nöfn virka spjaldsins og `%2` þau í hinu spjaldinu.

`%3` til `%9` eru orð sem þú ert beðin(n) um þegar atriðið keyrir. Lína `<Title` gefur spurningunni titil og
`<=text` fyllir inn svar til að byrja á.

Nöfn eru sett innan gæsalappa fyrir skelina þar sem þarf, svo ekki setja gæsalappir utan um þau. Skipanirnar
keyra í skel stjórnborðsins, eins og þú hefðir slegið þær inn.

## Skráartengingar

Fimm skrár til viðbótar í stillingamöppunni segja hvernig farið er með hverja gerð skrár. Hver hefur kafla fyrir
hverja skráargrímu.

| Skrá | Hvað hún ræður | Breytt úr |
|---|---|---|
| `extensions.ini` | Hvað `Enter` keyrir fyrir skrá | *Valkostir > Breyta endingaskrá* |
| `viewers.ini` | Hvað `F3` keyrir í stað skoðarans | *Valkostir > Skoðarar* |
| `editors.ini` | Hvað `F4` keyrir í stað ritilsins | *Valkostir > Ritlar* |
| `quickrun.ini` | Hvað `Ctrl+Shift+F1` til `Ctrl+Shift+F10` keyra | *Valkostir > Breyta hraðkeyrsluskrá* |
| `highlight.ini` | Hvernig ritillinn og skoðarinn lita skrá, og valkostir ritilsins fyrir hana | *Valkostir > Breyta litamerkingarskrá* |

`Alt+F3` notar alltaf skoðara Navigator sjálfs. `Alt+F4` notar forrit úr `editors.ini` á meðan `F4` notar ritil
Navigator, og öfugt; sjá [ritilinn](editor.md#að-opna-skrá). Hver skrá er skrifuð með dæmum í fyrsta sinn sem
Navigator ræsir. `highlight.ini` er lýst undir [Málskipunarlitun](editor.md#setningarlitun).
