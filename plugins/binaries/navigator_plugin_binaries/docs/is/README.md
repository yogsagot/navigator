# Vélarskrár

Viðbótin binaries sýnir hvað keyrsluskrá eða safn er. `F3` á slíkri skrá opnar hana sem tré, á sama hátt og `F3` sýnir
gögn JSON-skrár: opnaðu grein með `Enter` eða `Right`, leitaðu með `F7`, afritaðu gildi með `Ctrl+Shift+C`.
`Shift+F3` skiptir yfir í bæti skrárinnar og `Alt+F3` sýnir bætin strax í upphafi.

Skrá er þekkt á fyrstu bætum sínum, ekki á nafninu, svo forrit án endingar opnast líka:

| Gerð | Hvaðan hún kemur |
|---|---|
| ELF | Linux, BSD-kerfin og flest önnur Unix-kerfi: forrit, `.so`-söfn, `.o`-hlutaskrár, kjarnaeiningar |
| PE | Windows og EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS og iOS, þar á meðal alhliða skrár sem geyma fleiri en eina högun |

## Hvað tréð geymir

- **Skrá**: slóðin, stærðin og gerðin.
- **Haus**: 32 eða 64 bita, bætaröðin, örgjörvinn, tegundin (forrit, safn, hlutaskrá), inngangspunkturinn. Fyrir ELF
  einnig túlkur forritsins (kviki tengillinn).
- **Forritshausar**, **Hlutar** (ELF, PE), **Hleðsluskipanir** og **Hlutar** (Mach-O): hvar hver hluti er í skránni
  og í minni.
- **Kvikt** (ELF): söfnin sem hún þarf, eigið soname hennar og keyrsluslóðir hennar.
- **Nauðsynleg söfn**: hvert safn sem hún hleður og hvar það fyndist á þessari tölvu, eða *fannst ekki*. Fyrir ELF er
  þetta það sem kviki tengillinn myndi gera: keyrsluslóðirnar, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` og sjálfgefnu
  möppurnar, og aðeins safn fyrir sama örgjörva og sömu stærð er tekið. **Öll hlaðin söfn** fylgir líka þörfum
  safnanna sjálfra, eins og `ldd` gerir, án þess að keyra nokkuð. Fyrir Windows-skrá er aðeins leitað í hennar eigin
  möppu.
- **Tákn**, **Kvik tákn** (ELF, Mach-O), **Innflutt** og **Útflutt** (PE): hvert nafn, tegund þess og vistfang, eða
  *óskilgreint* þegar annað safn leggur það til.
- **Strengir**: runur af læsilegum texta í skránni, eins og `strings` finnur þær, hver undir sinni hliðrun.
- **Vandamál**: það sem ekki var hægt að lesa, þegar skráin er skemmd eða stýfð. Það sem var hægt að lesa er samt
  sýnt.

Stór skrá er lesin undir glugganum *Les skrá*, sem `Esc` hættir við. Aðeins skrár á diskinum eru lesnar svona; á öðru
drifi sýnir `F3` bætin.

Hægrismellivalmynd spjalds (undir *Viðbætur*) hefur *Upplýsingar um vélarskrár* á keyrsluskrá eða safni, sem opnar
tréð jafnvel þegar `F3` er stillt á að sýna bætin.

## Stillingar

`Valkostir > Stillingar > Vélarskrár`:

| Stilling | Hvað hún gerir |
|---|---|
| *F3 opnar upplýsingar um keyrsluskrá* | Ef slökkt er á henni sýnir `F3` bæti vélarskrár eins og hverrar annarrar skrár; hægrismellivalmyndin (undir *Viðbætur*) opnar samt tréð |
| *Stysti strengur* | Fæstu stafir í röð sem teljast strengur (6 í upphafi) |
| *Mesti fjöldi strengja* | Flestir strengir sem tréð geymir (50000 í upphafi); 0 listar enga og les hraðar |
