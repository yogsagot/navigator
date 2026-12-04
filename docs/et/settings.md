# Seaded

*Valikud > Seaded* koondab kõik seaded viieteistkümnele lehele. `Ctrl+PgUp` ja `Ctrl+PgDn` vahetavad lehti; menüü
*Valikud > Konfiguratsioon* ja *Valikud > Failihaldur* käsud avavad akna oma lehel. Kui hoida hiirt mõne valiku
kohal, näidatakse, mida see teeb.

*OK* rakendab muudatused kohe ja kirjutab need faili `navigator.ini`. *Loobu* loobub neist.

![Seadete aken lehel Kinnitused, lehtede kaardid ülaservas](shots/settings.svg)

## Süsteem

![Seadete aken lehel Süsteem: valikud, ajutine kataloog, tegevus ootamatu tõrke korral, seiskumise aruanne ja root-juurdepääs](shots/settings-system.svg)

- *Sisemine redaktor* ja *Sisemine vaatur*: `F4` ja `F3` kasutavad Navigatori enda redaktorit ja vaaturit. Kui need on
  välja lülitatud, käivitatakse programmid, mis on nimetatud muutujates `$EDITOR` ja `$PAGER`.
- *Süsteemi lõikelaud*: kopeerimine töölaua lõikelauale ja kleepimine sealt. Väljalülitatuna peab Navigator oma
  lõikelauda.
- *Näita peidetud faile*: uus paneel näitab peidetud faile. `Ctrl+H` lülitab ühte paneeli.
- *Sync pärast kopeerimist*: iga kopeeritud fail kirjutatakse kettale läbi, enne kui see loetakse tehtuks.
- *Sisemine terminal*: `Ctrl+O` näitab konsooli Navigatori sees. Väljalülitatuna antakse kogu terminal kestale.
- *Käsuaknad suurendatud* ja *Käsuaknad modaalsed*: kuidas avaneb eraldi aknas käivitatud käsk.
- *Ajutine kataloog*: kuhu ajutised failid lähevad. Tühi tähendab `$TMPDIR`.
- *Ootamatud tõrked*: ootamatu tõrke korral kas näidatakse teadet koos üksikasjadega või lõpetatakse Navigator ja
  trükitakse need välja.
- *Teata seiskumisest pärast*: mitu sekundit võib Navigator mitte reageerida, enne kui põhjus kirjutatakse faili
  `errors.log`.
- *Root-juurdepääs*: kuidas saab sammu, millelt õigus keelati, rootina uuesti teha: `sudo` kaudu, `pkexec` kaudu või
  mitte kunagi.
- *Root avatud jõudeolekus*: mitu minutit jääb root-juurdepääs pärast viimast kasutamist avatuks. Vt
  [Töö rootina](as-root.md).

## Käivitus

![Seadete aken lehel Käivitus: käivitamise ja lõpetamise valikud](shots/settings-startup.svg)

- *Käivita kasutajamenüü automaatselt*: kasutajamenüü (`F2`) avatakse Navigatori käivitumisel.
- *Tühjenda ajalugu*: ajaloo kirjed, mis pole kinnitatud, eemaldatakse igal käivitamisel.
- *Välju tunni jõudeoleku järel*: Navigator lõpetab töö pärast tundi, mil pole vajutatud ühtegi klahvi ega klõpsatud.
- *Salvesta töölaud automaatselt*: aknad salvestatakse väljumisel ja pannakse järgmisel käivitamisel tagasi.
- *Säilita kataloog*: aktiivne paneel jätab oma kataloogi pärast käsku ja taastatud töölaual.

## Liides

![Seadete aken lehel Liides: ekraani valikud, ajaloo suurus ja vihje viivitus ning keel, värvid, glüüfid, märgid, suund, kaardid ja aknariba](shots/settings-interface.svg)

- *Kell*, *Peida menüüriba*, *Peida klahviriba*: kell menüüribal, menüüriba ise kuni `F10`-ni ja klahviriba alumisel
  real.
- *ESC kasutajaekraanile*: `Esc` tühjal käsureal näitab konsooli kuni järgmise klahvini.
- *Peida käsurida* ja *Peida käsurida automaatselt*: käsurida peidetakse alati või siis, kui see on tühi.
- *Plokk-kursor lisamisel*: käsureal on ristkülikukujuline kursor.
- *Redaktori asukoht* ja *Vaaturi asukoht*: fail avatakse uuesti samas aknas ja samas kohas, kus see pooleli jäi.
- *Muutmise ajalugu*, *Vaatamise ajalugu*, *Kataloogide ajalugu*: peavad loendeid, mida näitavad `Alt+PgUp`,
  `Alt+PgDn` ja `Alt+Backspace`.
- *Ajaloo suurus*: mitu kirjet iga ajalooloend hoiab.
- *Vihje viivitus (ms)*: kui kaua hiir peab paigal olema, enne kui vihje ilmub; 0 tähendab, et vihjet ei näidata.
- *Keel*: pealdiste ja teadete keel.
- *Värvid*: mitu värvi terminalile saata.
- *Glüüfid*: milliseid märke terminali fondil eeldatakse olevat: tavaline ASCII, Unicode või Nerd Fondi ikoonid.
- *Hämarda dialoogide taga*: dialoogi taga olev osa joonistatakse hämaralt.
- *Märgid*: kuidas märkeruudud ja raadionupud joonistatakse.
- *Teksti suund*: vasakult paremale, paremalt vasakule või nii, nagu keel loetakse.
- *Seadete kaardid*: kus see aken oma kaarte näitab.
- *Aknad menüüs*: kas avatud aknad loetletakse menüüribal, numbri või pealkirjaga.

## Kinnitused

Iga märkeruut paneb Navigatori enne toimingut küsima: ühe faili kustutamine, mitme faili kustutamine, mittetühja
kataloogi kustutamine, kirjutuskaitstud failide kustutamine, kopeerimisel nimetatud kataloogi loomine, lohistamine,
väljumine, salvestamine redaktoris, järjehoidja kustutamine ja sellise käsuakna sulgemine, kus käsk alles töötab.

## Säästjad

![Seadete aken lehel Säästjad: valitud ja saadaolevad ekraanisäästjad ning aeg enne käivitumist](shots/settings-savers.svg)

Ekraanisäästja võtab ekraani üle pärast aega, mil pole vajutatud ühtegi klahvi ega klõpsatud.

- *Valitud* säästjad vahelduvad. *Lisa* toob ühe sisse loendist *Saadaval* ja *Eemalda* võtab selle välja.
- *Aeg* on ooteaeg või *Mitte kunagi*.
- *Hiirega kutsumine*: hiirekursori viimine paremasse ülanurka käivitab säästja kohe; kuni see on paremas alanurgas,
  ei käivitu ükski.

## Riik

![Seadete aken lehel Riik: kuupäevavorming, kellaaeg, nädala esimene päev, kalender ja näide](shots/settings-country.svg)

- *Kuupäev*: kuupäevade kirjutamise järjekord või *Oma*, kus vorming kirjutatakse lahtrisse *Oma vorming*.
- *Aeg*: 12- või 24-tunnine kell.
- *Nädal algab*: nädala esimene päev kalendrites.
- *Kalendrisüsteem* ja *Kalendrivaade*: millist kalendrit kalendriaken näitab ja kas see on gregoriuse kalendri
  kõrval.

*Näide* näitab valitud viisil kirjutatud kuupäeva ja kellaaega.

## Redaktor/vaatur

![Seadete aken lehel Redaktor/vaatur: redaktori valikud, vaaturi valikud, veerised, tabeldusmärgi suurus, reavahetus ja varukodeering](shots/settings-editor-viewer.svg)

Millega uus redaktori või vaaturi aken algab. Enamikku redaktori valikutest saab ühe akna jaoks ümber lülitada selle
menüüst *Valikud*.

Redaktori valikud:

- *Varukoopiad*: salvestamine klahviga `F2` jätab vana faili nimega `NAME.bak`.
- *Backspace vähendab taanet*: `Backspace` algtühikutes läheb tagasi ülaloleva rea taandeni.
- *Automaatsed sulud*: tähe `(`, `{` või `[` trükkimine trükib ka selle paarilise.
- *Autotaane*: `Enter` taandab uue rea sama palju kui eelmise.
- *Automurdmine* ja *Rööpjoondus murdmisel*: parempoolsest veerisest üle trükitud rida murtakse ja maha jäänud rida
  venitatakse veeriseni.
- *Vertikaalsed plokid*: plokid märgitakse veergudena.
- *Optimaalne täide*: tabeldusmärgini ulatuvad tühikud kirjutatakse tabeldusmärgina.
- *Rea esiletõst* ja *Veeru esiletõst*: kursori rida ja veerg tõstetakse esile.
- *Püsivad plokid*: plokk jääb märgituks, kui kursor liigub. *Plokkide ülekirjutus*, kui see on välja lülitatud:
  trükkimine ja kleepimine asendavad ploki.
- *Lukusta fail*: redaktor hoiab oma failil lukku, mida teised programmid näevad.
- *Tab-klahv lisab tab-i*: `Tab` lisab tabeldusmärgi, mitte tühikud.
- *Reanumbrid*: read nummerdatakse vasakul.
- *Keeleserver*: uus redaktor avab oma teksti [keeleserveris](editor.md#keeleserverid), mille `lsp.ini` selle jaoks
  nimetab. Vaikimisi väljas, sest see käivitab programmi.
- *Valikute riba*: alumine raam näitab akna valikuid ja klõps lülitab ühte.

Vaaturi valikud: *Hex-režiim* avab failid kuueteistkümnendkoodis, *Ridade murdmine* murrab pikad read ja *Valikute
riba* on nagu redaktoril.

- *Vasak veeris*, *Parem veeris*, *Lõik*: veerised [lõigu vormindamiseks](editor.md#veerised).
- *Tab-i suurus*: tabeldusmärgi laius.
- *Reavahetus (redaktor)*: reavahetus, mille uus fail saab.
- *Varukodeering*: milliseks redaktor faili loeb, kui see pole UTF-8.

## Vaatetüübid

![Seadete aken lehel Vaatetüübid: iga failitüüp, mida F3 eriliselt näitab, koos märkeruudu ja failimaskidega](shots/settings-viewer-types.svg)

Milliseid faile näitab `F3` muul kujul kui nende tekst: Markdown, reStructuredText ja HTML lehena, PDF oma tekstina,
pildid piltidena, CSV ja TSV tabelina ning struktureeritud failid (JSON, YAML, TOML, XML) puuna. Igaühel on märkeruut
selle sisselülitamiseks ja rida [failimaske](panels.md#failimaskid), mis ütlevad, millistele failidele see kehtib.
*SQLite andmebaasid* on mask failidele, mis avatakse andmebaasina.

## Failipaneelid

![Seadete aken lehel Failipaneelid: paneelide käitumise ja kuva valikud, parem nupp ning kataloogi seadete meeldejätmine](shots/settings-file-manager.svg)

Käitumine:

- *Automaatne kataloogi vahetus*: paneel järgib kursorit selle kõrval olevas puus.
- *Lohistamine veergudest*: faile saab hiirega paneelist välja lohistada.
- *Piiks pärast kopeerimist*: kopeerimise lõppedes heliseb terminali kell.
- *ENTER avab arhiivi*: `Enter` arhiivil läheb selle sisse nagu kataloogi.
- *ENTER haagib kettatõmmiseid*: `Enter` failil `.iso` või `.img` haagib selle ja avab.
- *SPACE vahetab valikut*, *DEL kustutab faile*, *BS - ülemkataloogi*: need klahvid toimivad paneelil, kui käsurida
  on tühi.
- *←/→ klahvid*: nooled, `Home` ja `End` muudavad käsurida, milles on tekst. Väljalülitatuna teevad nad seda koos
  klahviga `Shift`.
- *Paneelide autovärskendus*: paneel loeb oma kataloogi uuesti, kui see kettal muutub.
- *F8 teisaldab prügikasti*: `F8` teisaldab failid Prügikasti, selle asemel et need kustutada.
- *Muud failid töölauale*: `Enter` failil, mille jaoks pole programmi määratud, avab selle töölaua rakenduses.
- *Kursor viimasele kohale*: kataloogi naastes asetatakse kursor sinna, kus see jäi.
- *Milleri veeru laius*: veeru laius Milleri vaates.

Kuva:

- *Veergude pealkirjad*: veergude kohal olev pealkirjarida.
- *Teabe eraldaja*: loendi all olevate kokkuvõtete kohal olev joon.
- *Märgistusmärk* ja *Märk*: märgitud fail tähistatakse märgiga ning see valib, millise märgiga.
- *Lingi sihtkoha rida*: paneeli all olev rida näitab, kuhu sümbollink osutab.
- *Valikute lipud*: alumine raam näitab paneeli valikuid ja klõps lülitab ühte.
- *Giti olek*: giti töökaustas iga faili olek ja haru nimi pealkirjas.

*Parem nupp* valib, mida hiire parem nupp paneelil teeb: avab kontekstimenüü või märgib faile.
*Kataloogi seadete meeldejätmine* valib, millised kataloogid säilitavad oma sortimisjärjekorra, vaate, veerud ja
failimaski.

## Teabepaneel

![Seadete aken lehel Teabepaneel: teabepaneeli näidatavad read, kõik märgitud](shots/settings-drive-info.svg)

Milliseid ridu näitab teabepaneel (`Ctrl+L`): kataloogi nimi, selle kokkuvõtted, kursori all olev fail, andmekandja
üksikasjad, köite suurus, vaba ruum ja silt, masina mälu ning kataloogi teabefail.

## Paneelide vaikimisi

![Seadete aken lehel Paneelide vaikimisi: sortimisjärjekord, loendi all olevad read, vasak paneel ja paneeli režiim](shots/settings-panel-defaults.svg)

Kuidas uue failihalduri paneelid algavad.

- *Järjestus* ja *Vastupidi*: järjekord, milles failid loetletakse.
- *Kataloogi pikkus*: iga kataloogi suurus loetakse kokku ja näidatakse.
- *Praegune fail*, *Valitud failid*, *Kokkuvõtted*, *Vaba ruum*: loendi all olevad read.
- *Failide esiletõst*: failid värvitakse tüübi järgi.
- *Käivitatavad ees* ja *Arhiivid ees*: need failid loetletakse enne teisi.
- *Vasak paneel uues halduris on...*: failipaneel, teabepaneel, puu või mitte midagi.
- *Režiim*: lihtne, üksikasjalik või loendivaade.

## Veerud

![Seadete aken lehel Veerud: veerud kettale, failiotsingule ja arhiivile](shots/settings-column-defaults.svg)

Milliseid veerge paneel näitab oma üksikasjalikus vaates, eraldi kolme liiki loendite jaoks. `Alt+K` muudab neid ühe
paneeli jaoks; vt [Veergude seadistus](panels.md#veergude-seadistus).

- *Ketas*: kataloog kettal või serveris. Veerud on *Suurus*, *Atribuudid*, *Lingid* (mitu nime failil on),
  *Omanik* ja *Kuupäev*.
- *Otsing*: loend, millega [failiotsing](panels.md#faili-otsing) paneeli täidab. Samad veerud.
- *Arhiivid*: arhiivi sees. *Algne suurus*, *Pakitud suurus*, *Suhe* (kui palju see pakiti), *Atribuudid*, *Omanik*
  ja *Kuupäev*.

## Esiletõst

![Seadete aken lehel Esiletõst: viie paneelide värvitava rühma failimaskid](shots/settings-highlight-groups.svg)

Viie rühma [failimaskid](panels.md#failimaskid), mida paneelid värvivad: *Pildid*, *Heli ja video*, *Dokumendid*,
*Lähtekood* ja *Ajutised failid*. Fail, mis vastab rühma maskile, loetletakse selle rühma värviga, kui paneelil on
märgitud *Failide esiletõst*. Värvid ise on teema omad ja neid muudetakse menüüs *Valikud > Värvid*
([Värvid](customizing.md#värvid)).

Need rühmad värvivad nimesid paneelides; milliseid värve saab faili sisemine tekst vaaturis ja redaktoris, määratakse
failis `highlight.ini` ([Süntaksi esiletõst](editor.md#süntaksi-esiletõst)).

## Side

![Seadete aken lehel Side: ühenduste ajad, toodud failid, töölaua lõimimine, ssh valikud ja teavitused](shots/settings-remote.svg)

- *Keep-alive iga*: kui tihti saadetakse sõnum, et serveriühendus avatuks jääks.
- *Ühendamine ootab*: kui kaua oodata serveri vastust.
- *Sulge jõude ühendus*: kui kaua kasutamata ühendus avatuks jääb.
- *Otsi muudatusi iga*: kui tihti serveri kataloogi muudatuste suhtes kontrollitakse.
- *Programmi muudetud toodud fail läheb tagasi*: kas selline fail laaditakse uuesti üles: pärast küsimist, alati või
  mitte kunagi.
- *Töölaua lõimimine*: millise töölaua teenuseid kasutatakse köidete, ühenduste ja failide avamise jaoks.
- *Kaugkesta ssh valikud*: sõnad, mis lisatakse iga kaugkesta käsule `ssh`.
- *Teavita, kui pikk toiming lõpeb järelevalveta*: kuidas töölauale teatatakse, et pikk toiming on lõppenud,
  kui terminal oli taustal.

## Tööriistad

![Seadete aken lehel Tööriistad: age'i identiteedifailid ning kui tihti protsesside loend, teenused ja süsteemimonitor loevad](shots/settings-tools.svg)

- *Age identiteedifailid*: võtmefailid, millega `age` dekrüpteerib.
- *Protsesside loend loeb iga*, *Teenused loevad iga*, *Süsteemimonitor loeb iga*: kui tihti need aknad värskenduvad.
- *Teenuste haldur*: millise teenuste haldjaga teenuste aken räägib.
- *Žurnaali read, mida F3 näitab*: kui palju teenuse logi `F3` avamisel näitab.
