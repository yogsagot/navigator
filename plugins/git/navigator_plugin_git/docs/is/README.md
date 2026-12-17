# Git

git-viðbótin færir git inn í Navigator: stöðu hverrar skrár og greinina á spjöldunum, og git-verkfæri PyCharm --
sögu geymslu með greinum hennar, glugga til að sviðsetja breytingar og gera commit, og greinareitinn. Hún vinnur með
geymsluna sem virka spjaldið er í og keyrir sjálf skipunina `git`, svo hún þarf aðeins git uppsett og ekkert annað.

| Skipun | Lykill | Hvað hún opnar |
|---|---|---|
| `Tól > Viðbætur > Git > Annáll` | `Ctrl+Shift+G` | [Annállinn](#annállinn) |
| `Tól > Viðbætur > Git > Commit...` | `Alt+Shift+G` | [Commit-glugginn](#commit-glugginn) |
| `Tól > Viðbætur > Git > Greinar...` | `Ctrl+Shift+B` | [Greinar](#greinar) |

Lykill sem önnur viðbót eða þínir eigin flýtilyklar nota þegar er látinn vera laus;
`Valkostir > Uppsetning > Flýtilyklar` sýnir lykla glugganna undir *Git-annáll* og *Git-commit*. Utan geymslu eru
skipanirnar gráar og valmyndin segir hvers vegna. Samhengisvalmynd skrár á spjaldi (hægrismellur, undir *Viðbætur*)
hefur *Git: saga þessarar skrár*, sem opnar annál þeirrar skrár einnar.

## Annállinn

Greinarnar eru til vinstri: *Allar greinar*, sú sem er virk (*HEAD*), staðbundnu greinarnar, fjartengdu greinarnar
eftir fjartengingu, og tögin. `Enter` á einni sýnir sögu hennar.

Commit-in eru til hægri, nýjasta efst, hvert með commit-grafinu, greinunum og tögunum sem vísa á það, efni, höfundi,
dagsetningu og stuttu hash. Það sem þú skrifar fer í *Sía*-línuna fyrir ofan þau, sem heldur aðeins þeim commit-um
þar sem efnið, höfundurinn eða hash-ið inniheldur hvert orð sem skrifað var. Annállinn les jafnmörg commit og
`Valkostir > Stillingar > Git` segir til um (1000 í upphafi).

Undir commit-unum eru það sem er undir bendlinum (hash þess, höfundur, dagsetning og öll skilaboðin) og skrárnar sem
það breytti. `Enter` eða `F3` á skrá sýnir hana hlið við hlið við útgáfu hennar fyrir commit-ið.

| Lykill | Hvað hann gerir |
|---|---|
| `Tab`, `Shift+Tab` | Færa sig á milli greinanna, commit-anna og skránna |
| `Enter` | Á grein: sýna sögu hennar; á commit: fara í skrár þess; á skrá: sýna breytingar hennar |
| `F3` | Skráin undir bendlinum við hlið útgáfu hennar fyrir commit-ið |
| `Ctrl+A` | Saga allra greina |
| `Ctrl+R` | Lesa geymsluna aftur |
| `Esc` | Loka glugganum |

## Commit-glugginn

Breytingarnar í vinnutrénu, undir *Árekstrar*, *Sviðsett*, *Breytingar* og *Ekki rakið*, hver skrá með stafnum sem
spjöldin gefa henni: `M` breytt, `A` bætt við, `D` eytt, `R` endurnefnd, `?` ekki rakin, `U` í árekstri. Skrá sem er
breytt bæði í því sem er sviðsett og eftir það er sýnd tvisvar.

| Lykill | Hvað hann gerir |
|---|---|
| `Space`, `Ins` | Sviðsetja skrána undir bendlinum, eða afsviðsetja hana ef hún er sviðsett; á fyrirsögn hóps, allan hópinn. Að sviðsetja skrá í árekstri merkir hann leystan |
| `Gray +`, `Gray -` | Sviðsetja allar breytingar, afsviðsetja allt |
| `Enter`, `F3` | Skráin við hlið hinnar útgáfu sinnar: sviðsett skrá við hlið útgáfu HEAD, hinar við hlið þess sem er sviðsett |
| `F4` | Breyta skránni |
| `Ctrl+Enter` | Gera commit |
| `Ctrl+R` | Lesa vinnutréð aftur |

Skrifaðu skilaboðin í *Skilaboð*-línuna, eða þau öll í ritli Navigator með *Skilaboð...*: vistaðu þau þar og glugginn
tekur þau aftur til sín. Hakaðu við *Lagfæra síðasta* til að breyta síðasta commit í stað þess að gera nýtt; tóm
skilaboð eru þá fyllt með skilaboðum síðasta commit. *Commit* er grátt þar til eitthvað er sviðsett og skilaboð eru
komin. *Afturkalla...* tekur til baka breytingarnar á skránni undir bendlinum (eða á heilum hópi, á fyrirsögn hans)
eftir að hafa spurt; skrár sem git rekur ekki eru látnar í friði.

Glugginn les vinnutréð aftur í hvert sinn sem Navigator vistar skrá eða lýkur við að afrita, færa eða eyða.

Aðrar viðbætur geta bætt leiðum til að skrifa skilaboðin við *Git*-valmynd gluggans: *Stinga upp á skilaboðum
(Aðstoð)...* í assistant-viðbótinni skrifar þau út frá því sem er sviðsett.

## Greinar

Reitur með greinunum: titill hans er virka greinin, síðan koma *Ný grein...*, *Skipta yfir á tag eða útgáfu...*,
staðbundnu greinarnar og þær fjartengdu. Þegar grein er valin opnast það sem hægt er að gera við hana:

- *Skipta yfir* skiptir yfir á hana. Fjartengd grein er sótt sem ný staðbundin grein sem fylgir henni.
- *Ný grein héðan...* býr til grein sem byrjar þar og skiptir yfir á hana.
- *Bræða inn í núverandi* bræðir hana inn í virku greinina. Þegar samruninn stöðvast á árekstrum segir reitur frá því:
  leystu þá, sviðsettu skrárnar í Commit-glugganum og gerðu commit.
- *Endurnefna...* endurnefnir staðbundna grein.
- *Eyða* eyðir staðbundinni grein eftir að hafa spurt. Grein sem á commit sem eru ekki á neinni annarri grein er
  aðeins eytt eftir aðra spurningu.

Þegar git neitar (til dæmis ef breytingar eru í vinnutrénu sem skiptin myndu skrifa yfir) eru skilaboð þess sjálfs
sýnd. Eftir hverja breytingu lesa spjöldin og opnir gluggar viðbótarinnar geymsluna aftur.

## Staða á spjöldunum

Í git-vinnutré endar hver skrá og mappa sem spjald listar á staf, í litum *VCS*-færslnanna í `Valkostir > Litir`:

| Stafur | Merking |
|---|---|
| `M` | Breytt |
| `A` | Bætt við (sviðsett) |
| `D` | Eytt |
| `R` | Endurnefnd eða afrituð |
| `?` | Ekki rakin |
| `!` | Hunsuð |
| `U` | Ósameinuð: árekstur sem þarf að leysa |

Mappa fær sterkasta stafinn af því sem er breytt undir henni (`U`, síðan `M`, `D`, `R`, `A`, `?`); hunsuð skrá segir
ekkert um möppuna sína. Titill spjaldsins nefnir greinina, ásamt því hve langt hún er á undan og á eftir upstream
sínu (`main ↑2↓1`; laust HEAD sýnir commit sitt), og vísbending titilsins segir það sama í orðum. Greinin víkur áður
en slóðin yrði stytt svo mikið að ekki væri hægt að lesa hana.

Git er lesið eftir hverja skráningu, á eigin þræði viðbótarinnar, svo hægt `git status` heldur aldrei spjaldi uppi.
Þegar *Uppfæra spjöld sjálfkrafa* er virkt (`Valkostir > Skráastjóri > Stillingar`) sést `git add` eða `git commit`
sem gert er utan Navigator strax. Aðeins staðbundni diskurinn er lesinn, aldrei safnskrá eða *Finna:*-listi.

## Stillingar

`Valkostir > Stillingar > Git`:

| Stilling | Hvað hún gerir |
|---|---|
| *Commit lesin í einu* | Hve mörg commit annállinn les |
| *Teikna commit-grafið* | Grafið við hlið efnislínanna |
| *Opna annálinn með öllum greinum* | Annállinn byrjar á sögu allra greina, annars á virku greininni |
| *Staða Git* | Stafur hverrar skrár og greinin á spjöldunum ([Staða á spjöldunum](#staða-á-spjöldunum)) |
