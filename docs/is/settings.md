# Stillingar

*Valkostir > Stillingar* geymir allar stillingar á fimmtán síðum. `Ctrl+PgUp` og `Ctrl+PgDn` skipta um síðu; atriðin
undir *Valkostir > Uppsetning* og *Valkostir > Skráastjóri* opna gluggann á sinni eigin síðu. Ef músin hvílir á
valkosti birtist hvað hann gerir.

*OK* beitir breytingunum strax og skrifar þær í `navigator.ini`. *Hætta við* fleygir þeim.

![Stillingagluggi á síðunni Staðfestingar, með flipa síðnanna efst](shots/settings.svg)

## Kerfi

![Stillingagluggi á síðunni Kerfi: valkostirnir, bráðabirgðamappan, hvað gera skal við óvænta villu, tilkynning um frost og root-aðgangur](shots/settings-system.svg)

- *Innbyggður ritill* og *Innbyggður skoðari*: `F4` og `F3` nota ritil og skoðara Navigator. Séu þeir af keyra þau
  forritið sem `$EDITOR` og `$PAGER` nefna.
- *Klippiborð kerfis*: afrita á og líma af klippiborði skjáborðsins. Sé það af heldur Navigator sínu eigin
  klippiborði.
- *Sýna faldar skrár*: nýtt spjald sýnir faldar skrár. `Ctrl+H` skiptir fyrir eitt spjald.
- *Samstilla eftir afritun*: hver afrituð skrá er skrifuð út á diskinn áður en hún telst búin.
- *Innbyggð útstöð*: `Ctrl+O` sýnir skipanagluggann inni í Navigator. Sé það af fær skelin alla útstöðina.
- *Stækkaðir gluggar* og *Læstir gluggar*: hvernig skipun sem er keyrð í glugga af sjálfri sér opnast.
- *Bráðabirgðamappa*: hvert bráðabirgðaskrár fara. Tómt þýðir `$TMPDIR`.
- *Óvæntar villur*: óvænt villa sýnir annaðhvort skilaboð með upplýsingum um hana, eða lokar Navigator og prentar
  þær.
- *Tilkynna frost eftir*: hve margar sekúndur Navigator má hætta að svara áður en ástæðan er skrifuð í
  `errors.log`.
- *Root-aðgangur*: hvernig má gera aftur sem root skref sem var neitað um heimild: með `sudo`, með `pkexec`, eða
  aldrei.
- *Halda root opnu*: hve margar mínútur root-aðgangur helst opinn eftir síðustu notkun. Sjá
  [Að vinna sem root](as-root.md).

## Ræsing

![Stillingagluggi á síðunni Ræsing: valkostir við ræsingu og lokun](shots/settings-startup.svg)

- *Keyra notandavalmynd*: notandavalmyndin (`F2`) opnast þegar Navigator ræsist.
- *Hreinsa feril*: ferilfærslur sem eru ekki festar eru fjarlægðar við hverja ræsingu.
- *Hætta eftir klst. aðgerðaleysi*: Navigator hættir eftir klukkustund án lykils eða smells.
- *Vista skjáborð sjálfkrafa*: gluggarnir eru vistaðir þegar þú hættir og settir aftur við næstu ræsingu.
- *Halda möppu*: virka spjaldið heldur möppu sinni eftir skipun, og í endurheimtu skjáborði.

## Viðmót

![Stillingagluggi á síðunni Viðmót: valkostir skjásins, stærð ferils og töf ábendinga, og tungumál, litir, tákn, merki, stefna, flipar og gluggastika](shots/settings-interface.svg)

- *Klukka*, *Fela valmyndastiku*, *Fela stöðulínu*: klukkan á valmyndastikunni, valmyndastikan sjálf þar til `F10`
  er ýtt, og lyklastikan á neðstu línu.
- *ESC fyrir notandaskjá*: `Esc` á tómri skipanalínu sýnir skipanagluggann þar til næsti lykill er sleginn.
- *Fela skipanalínu* og *Fela skipanalínu sjálfkrafa*: fela skipanalínuna alltaf, eða meðan hún er tóm.
- *Blokkbendill*: blokkbendill á skipanalínunni.
- *Staða ritils* og *Staða skoðara*: skrá opnast aftur í glugganum, og á þeim stað, sem hún var skilin eftir í.
- *Skrá breytingaferil*, *Skrá skoðunarferil*, *Fylgja möppum*: halda listana sem `Alt+PgUp`, `Alt+PgDn` og
  `Alt+Backspace` sýna.
- *Stærð ferils*: hve margar færslur hver ferilslisti geymir.
- *Töf ábendinga (ms)*: hve lengi músin hvílir áður en ábending birtist; 0 fyrir enga.
- *Tungumál*: tungumál textans og skilaboðanna.
- *Litir*: hve marga liti á að senda til útstöðvarinnar.
- *Tákn*: hvaða stafi leturgerð útstöðvarinnar er talin hafa: venjulegan ASCII, Unicode eða tákn úr Nerd Font.
- *Deyfa bak við glugga*: það sem er bak við glugga er málað daufara.
- *Merki*: hvernig gátreitir og valhnappar eru teiknaðir.
- *Textastefna*: frá vinstri til hægri, frá hægri til vinstri, eða eins og tungumálið er lesið.
- *Flipar*: hvar þessi gluggi sýnir flipa sína.
- *Gluggastika*: hvort opnu gluggarnir eru taldir upp á valmyndastikunni, með númeri eða með titlum.

## Staðfestingar

Hver gátreitur lætur Navigator spyrja áður en aðgerðin er gerð: að eyða einni skrá, að eyða nokkrum, að eyða möppu sem
er ekki tóm, að eyða skrám sem eru skrifvarðar, að búa til möppu sem afritun nefnir, að draga og sleppa, að hætta, að
vista í ritlinum, að eyða bókamerki, og að loka skipanaglugga þar sem skipunin er enn í gangi.

## Skjáhvílur

![Stillingagluggi á síðunni Skjáhvílur: valdar og tiltækar skjáhvílur, og tíminn áður en ein ræsist](shots/settings-savers.svg)

Skjáhvíla tekur yfir skjáinn eftir tíma án lykils eða smells.

- *Valdar* skjáhvílur skiptast á. *Bæta við* flytur eina inn úr *Tiltækir* og *Fjarlægja* tekur hana út.
- *Tími* er hve lengi á að bíða, eða *Aldrei*.
- *Kalla með músinni*: ef bendillinn er færður í efra hægra hornið ræsist skjáhvíla strax; meðan hann er í neðra
  hægra horninu ræsist engin.

## Land

![Stillingagluggi á síðunni Land: dagsetningarsniðið, tíminn, fyrsti dagur vikunnar, dagatalið og dæmi](shots/settings-country.svg)

- *Dagsetning*: í hvaða röð dagsetningar eru skrifaðar, eða *Eigið* með sniðið skrifað á línuna *Eigið snið*.
- *Tími*: 12 tíma eða 24 tíma klukka.
- *Vika hefst*: fyrsti dagur vikunnar í dagatölum.
- *Dagatalskerfi* og *Dagatalssýn*: hvaða dagatal glugginn *Dagatal* sýnir, og hvort það stendur við hlið þess
  gregoríska.

*Dæmi* sýnir dagsetningu og tíma skrifuð eins og valið var.

## Ritill/Skoðari

![Stillingagluggi á síðunni Ritill/Skoðari: valkostir ritilsins, skoðarans, spássíur, dálkbil, línuskil og varakóðun](shots/settings-editor-viewer.svg)

Það sem nýr ritill eða skoðari byrjar með. Flestum valkostum ritilsins má skipta fyrir einn glugga úr valmyndinni
*Valkostir* hans.

Valkostir ritilsins:

- *Gera öryggisafrit*: vistun með `F2` heldur gömlu skránni sem `NAME.bak`.
- *Backspace minnkar inndrátt*: `Backspace` í upphafsbilunum fer aftur í inndrátt línu fyrir ofan.
- *Sjálfvirkir svigar*: þegar `(`, `{` eða `[` er skrifað er líka skrifuð hliðstæða þess.
- *Sjálfvirkur inndráttur*: `Enter` dregur nýju línuna inn eins og þá fyrir ofan.
- *Sjálfvirk línuskipting* og *Jafna við línuskiptingu*: lína sem er skrifuð út fyrir hægri spássíu er skipt, og
  línan sem verður eftir er breikkuð að spássíunni.
- *Lóðréttar blokkir*: blokkir eru merktar sem dálkar.
- *Besta fylling*: bil sem ná að dálkastoppi eru skrifuð sem dálkstafur.
- *Lýsa línu* og *Lýsa dálk*: lína og dálkur bendilsins eru lýst.
- *Varandi blokkir*: blokkin helst merkt þegar bendillinn færist. *Yfirskrifa blokkir*, þegar það er af: ritun og
  líming koma í stað blokkarinnar.
- *Læsa skrá*: ritillinn heldur læsingu á skránni sem önnur forrit sjá.
- *Tab-lykill setur dálkstafi*: `Tab` setur inn dálkstaf, ekki bil.
- *Línunúmer*: línur eru númeraðar vinstra megin.
- *Tungumálaþjónn*: nýr ritill opnar texta sinn á [tungumálaþjóninum](editor.md#tungumálaþjónar) sem `lsp.ini`
  nefnir fyrir hann. Af sjálfgefið, þar sem þetta ræsir forrit.
- *Valkostastika*: neðri rammi sýnir valkosti gluggans og smellur skiptir einum.

Valkostir skoðarans: *Sextándunarhamur* opnar skrár í sextándakerfi, *Skipta línum* skiptir löngum línum og
*Valkostastika* er eins og hjá ritlinum.

- *Vinstri spássía*, *Hægri spássía*, *Efnisgrein*: spássíurnar fyrir
  [efnisgreinasnið](editor.md#spássíur).
- *Dálkbil*: breidd dálkstafs.
- *Línuskil (ritill)*: línulokin sem ný skrá fær.
- *Varakóðun*: hvernig ritillinn les skrá þegar hún er ekki UTF-8.

## Gerðir skoðara

![Stillingagluggi á síðunni Gerðir skoðara: hver skráargerð sem F3 sýnir sérstaklega, með reit til að kveikja á henni og skráargrímum hennar](shots/settings-viewer-types.svg)

Hvaða skrár `F3` sýnir sem eitthvað annað en texta þeirra: Markdown, reStructuredText og HTML sem síðu, PDF sem texta
sinn, myndir sem myndir, CSV og TSV sem töflu, og skipulagðar skrár (JSON, YAML, TOML, XML) sem tré. Hver gerð hefur
reit til að kveikja á henni og línu með [skráargrímum](panels.md#skráamynstur) sem segja á hvaða skrár hún gildir.
*SQLite-gagnagrunnar* er gríman fyrir skrár sem opna á sem gagnagrunn.

## Skráaspjöld

![Stillingagluggi á síðunni Skráaspjöld: hegðun og birtingarvalkostir spjaldanna, hægri hnappurinn og að muna möppustillingar](shots/settings-file-manager.svg)

Hegðun:

- *Sjálfvirk möppuskipti*: spjaldið fylgir bendlinum í trénu við hliðina.
- *Draga-og-sleppa úr dálkum*: draga má skrár út úr spjaldi með músinni.
- *Píp eftir afritun*: bjalla útstöðvarinnar hringir þegar afritun lýkur.
- *ENTER opnar safnskrár*: `Enter` á safnskrá fer inn í hana eins og möppu.
- *ENTER tengir diskmyndir*: `Enter` á `.iso` eða `.img` skrá tengir hana og opnar.
- *SPACE skiptir vali*, *DEL eyðir skrám*, *BS - yfirmappa*: þessir lyklar verka á spjaldið meðan skipanalínan er
  tóm.
- *Nota ←/→ lykla*: örvarnar, `Home` og `End` breyta skipanalínu sem hefur texta. Séu þeir af gera þeir það með
  `Shift`.
- *Uppfæra spjöld sjálfkrafa*: spjald les möppu sína aftur þegar hún breytist á disknum.
- *F8 færir í rusl*: `F8` færir skrár í Ruslafötuna í stað þess að eyða þeim.
- *Aðrar skrár á skjáborð*: `Enter` á skrá sem ekkert forrit er stillt fyrir opnar hana í forriti skjáborðsins.
- *Aftur á síðasta stað bendils*: þegar komið er aftur í möppu fer bendillinn þangað sem hann var skilinn eftir.
- *Breidd Miller-dálks*: breidd dálks í Miller-sýn.

Birting:

- *Dálkatitlar*: fyrirsagnaröð yfir dálkunum.
- *Upplýsingaskil*: lína yfir samtölunum undir listanum.
- *Merkjastafur* og *Merki*: merkt skrá er auðkennd með tákni, og hvaða tákn það er.
- *Lína tengilmarks*: lína undir spjaldinu sýnir hvert táknrænn tengill bendir.
- *Valkostaflögg*: neðri rammi sýnir valkosti spjaldsins og smellur skiptir einum.
- *Staða Git*: í git-vinnutré, staða hverrar skrár, og greinin í titlinum.

*Hægri hnappur* velur hvað hægri músarhnappurinn gerir í spjaldi: opna samhengisvalmynd, eða merkja skrár.
*Muna möppustillingar* velur hvaða möppur halda sinni eigin röðun, sýn, dálkum og skráargrímu.

## Upplýsingaspjald

![Stillingagluggi á síðunni Upplýsingaspjald: línurnar sem upplýsingaspjaldið sýnir, allar með hak](shots/settings-drive-info.svg)

Hvaða línur upplýsingaspjaldið (`Ctrl+L`) sýnir: heiti möppunnar, samtölur hennar, skráin undir bendlinum,
upplýsingar um miðil, stærð drifsins, laust pláss og nafn, minni vélarinnar, og upplýsingaskrá möppunnar.

## Sjálfgefið spjald

![Stillingagluggi á síðunni Sjálfgefið spjald: röðunin, línurnar undir listanum, vinstra spjaldið og hamur spjaldsins](shots/settings-panel-defaults.svg)

Hvernig spjöld nýs skráastjóra byrja.

- *Raða eftir* og *Öfug röð*: í hvaða röð skrár eru listaðar.
- *Stærð möppu*: stærð hverrar möppu er talin og sýnd.
- *Núverandi skrá*, *Valdar skrár*, *Samtölur*, *Laust pláss*: línurnar undir listanum.
- *Litamerking skráa*: skrár eru litaðar eftir gerð.
- *Keyranlegar fyrst* og *Safnskrár fyrst*: þær skrár eru listaðar á undan hinum.
- *Vinstra spjald í nýjum stjóra verður*: skráaspjald, upplýsingaspjaldið, tré eða ekkert.
- *Hamur*: einföld, ítarleg eða listasýn.

## Dálkar

![Stillingagluggi á síðunni Dálkar: dálkarnir fyrir diskinn, fyrir skráaleit og fyrir safnskrá](shots/settings-column-defaults.svg)

Hvaða dálka spjald sýnir í ítarlegri sýn sinni, aðgreinda fyrir þrjár gerðir lista. `Alt+K` breytir þeim fyrir eitt
spjald; sjá [Uppsetning dálka](panels.md#dálkastillingar).

- *Drif*: mappa á disknum eða á þjóni. Dálkarnir eru *Stærð*, *Eigindi*, *Tenglar* (hve mörg nöfn skráin hefur),
  *Eigandi* og *Dagsetning*.
- *Leit*: listinn sem [Leita að skrá](panels.md#finna-skrá) fyllir spjald með. Sömu dálkar.
- *Safnskrár*: inni í safnskrá. *Upprunaleg stærð*, *Þjöppuð stærð*, *Hlutfall* (hve mikið hún var þjöppuð),
  *Eigindi*, *Eigandi* og *Dagsetning*.

## Litamerking

![Stillingagluggi á síðunni Litamerking: skráargrímur fimm hópanna sem spjöldin lita](shots/settings-highlight-groups.svg)

[Skráargrímur](panels.md#skráamynstur) hópanna fimm sem spjöldin lita: *Myndir*, *Hljóð og myndskeið*, *Skjöl*,
*Frumkóði* og *Bráðabirgða*. Skrá sem passar við grímu hóps er listuð í lit hópsins meðan *Litamerking skráa* er
valið fyrir spjaldið. Litirnir sjálfir tilheyra þemanu og er breytt undir *Valkostir > Litir*
([Litir](customizing.md#litir)).

Þessir hópar lita nöfn í spjöldunum; hvaða liti texti inni í skrá fær í skoðaranum og ritlinum er stillt í
`highlight.ini` ([Málskipanalitun](editor.md#setningarlitun)).

## Samskipti

![Stillingagluggi á síðunni Samskipti: tímastillingar tenginga, sóttar skrár, samþætting skjáborðs, ssh-valkostir og tilkynningar](shots/settings-remote.svg)

- *Keep-alive á*: hve oft skilaboð eru send til að halda tengingu við þjón opinni.
- *Tenging bíður*: hve lengi á að bíða eftir að þjónn svari.
- *Loka aðgerðalausri eftir*: hve lengi ónotuð tenging helst opin.
- *Leita breytinga á*: hve oft mappa á þjóni er athuguð með tilliti til breytinga.
- *Sótt skrá sem forrit breytti fer til baka*: hvort slík skrá er send aftur upp: eftir fyrirspurn, alltaf, eða
  aldrei.
- *Samþætting skjáborðs*: þjónusta hvaða skjáborðs er notuð fyrir drif, tengla og opnun skráa.
- *ssh-valkostir fjarskeljar*: orð sem er bætt við `ssh` skipun hverrar fjarskeljar.
- *Láta vita þegar löng aðgerð lýkur*: hvernig skjáborðinu er sagt að löng aðgerð hafi endað meðan útstöðin var í
  bakgrunni.

## Tól

![Stillingagluggi á síðunni Tól: auðkennisskrár age, og hve oft ferlalistinn, þjónusturnar og kerfisvakinn lesa](shots/settings-tools.svg)

- *Age-auðkennisskrár*: lyklaskrárnar sem `age` afkóðar með.
- *Ferlalisti les á*, *Þjónustur lesa á*, *Kerfisvaki les á*: hve oft þeir gluggar uppfærast.
- *Þjónustustjóri*: við hvaða þjónustustjóra glugginn Þjónustur talar.
- *Dagbókarlínur í F3*: hve mikið af dagbók þjónustu `F3` opnar á.
