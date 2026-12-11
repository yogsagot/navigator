# API bezeroa

![Eskaera bat API bezeroan: metodoa eta URLa, ingurunea, eskaeraren orriak eta itzulitako JSONa](shots/api-request.svg)

API bezeroak HTTP eskaerak bidaltzen ditu eta itzultzen dena erakusten du, Postmanek eta Brunok egiten duten bezala.
Eskaerak Brunok bezala gordetzen ditu: **bilduma** bat `bruno.json` fitxategi bat duen karpeta bat da, eta eskaera
bakoitza haren barruko `.bru` testu-fitxategi bat, beraz bilduma bat panel batean arakatu, giten gorde eta Brunon ere
ireki daiteke.

`.bru` fitxategi batean `Enter` sakatuz gero, eskaera bere leihoan irekitzen da. Gainerakoa *Tresnak > Osagarriak >
API bezeroa* menuan dago:

| Sarrera | Zer egiten duen |
|---|---|
| *Eskaera berria...* | Eskaera bat panelaren karpetan, koadro batean izendatua. Inongo bildumatan ez dagoen karpeta bat bilduma bihurtzen da |
| *Inportatu cURL...* | `curl` komando bat, itsatsia, eskaera berri gisa irekia |
| *Inportatu Postman...* | Postman bilduma bat (v2.1) bilduma bihurtuta, panelaren karpetako karpeta berri batean |
| *Inportatu OpenAPI...* | OpenAPI 3 dokumentu bat (JSON edo YAML) bilduma bihurtuta: eskaera bat eragiketa bakoitzeko, karpeta bat etiketa bakoitzeko, ingurune bat zerbitzari bakoitzeko |
| *Inguruneak...* | Panela dagoen bildumaren inguruneak |
| *Historia...* | Bidalitakoa, berrienak lehenik |

## Eskaeraren leihoa

Goiko lerroan metodoa, URLa eta *Bidali* daude; haren azpikoan, eskaeraren `{{variables}}` betetzeko erabiltzen den
**ingurunea**. Horien azpian daude eskaeraren orriak:

- *Parametroak*: kontsulta. URLari jarraitzen dio, eta URLak hari.
- *Goiburuak*: eskaeraren beraren goiburuak. Haren karpetenak eta bildumarenak (`folder.bru`, `collection.bru`)
  bidaltzean gehitzen dira, eskaerarenak lehentasuna duela.
- *Gorputza*: haren mota -- bat ere ez, JSON, testua, XML, URL bidez kodetutako inprimakia edo multipart inprimakia --
  eta haren testua, editorean, edo haren eremuak. Balioa `@file(path)` duen multipart eremu batek fitxategi hori
  bidaltzen du.
- *Autentifikazioa*: bat ere ez, *inherit* (karpetarena edo bildumarena), Basic, Bearer, API gako bat goiburu batean
  edo kontsultan, edo OAuth2 bezero-kredentzialak, zeinen tokena behin eskuratzen den eta iraungi arte gordetzen den.
- *Aldagaiak*: eskaeraren beraren aldagaiak.

Lerroz osatutako orri batean, `Ins`-ek bat gehitzen du, `Enter`-ek editatzen du, `Del`-ek ezabatzen du eta `Space`-k
bidalia eta gordea baina bidali gabea artean txandakatzen du, zerrendaren ondoko botoiek bezala.

Orrien azpian itzuli dena dago: egoera, behar izan zuen denbora eta tamaina, ondoren gorputza -- JSONa koskatuta eta
koloreztatuta, Markdown eta HTML `F3`-k erakusten dituen bezala -- eta goiburuak. Ezerk ezartzen ez duen aldagaia
ingurunearen ondoan izendatzen da, eta idatzita dagoen bezala bidaltzen da.

| Tekla | Zer egiten duen |
|---|---|
| `Ctrl+Enter` | Eskaera bidaltzen du. *Eskaera > Gelditu* aukerak geldiarazten du |
| `F2` | Eskaera bere `.bru` fitxategian gordetzen du. Inoiz gorde gabeko eskaera batek izen bat eskatzen du |
| `F3` | Erantzunaren gorputza ikustaile-leiho batean |
| `Shift+F3` | JSON gorputz bat `F3`-ren datu-zuhaitz gisa |
| `Shift+F2` | Erantzunaren gorputza fitxategi batean gordetzen du |

*Eskaera > Kopiatu cURL gisa* aukerak eskaera arbelean jartzen du `curl` komando gisa, aldagaiak beteta eta
autentifikazioa gehituta. Gordetzeak leihoak erakusten ez duena mantentzen du: Brunon egindako bilduma batek bere
script eta probak gordetzen ditu, API bezeroak exekutatzen ez dituenak.

## Aldagaiak eta inguruneak

URLan, goiburu batean, eremu batean edo gorputzean dagoen `{{name}}` eskaera bidaltzean betetzen da, hura ezartzen
duen hauetako lehenetik: eskaeraren beraren aldagaiak, haren karpetenak (hurbilena lehenik), aukeratutako ingurunea,
eta azkenik bildumarenak. `{{process.env.NAME}}`-k `bruno.json`-en ondoko `.env` fitxategia irakurtzen du, eta
ondoren Navigatorren beraren ingurunea.

*Inguruneak...* aukerak bildumaren inguruneak (`environments/NAME.bru`) eta bakoitzaren aldagaiak zerrendatzen ditu.
*Sekretua* gisa markatutako aldagai batek bere balioa mahaigainaren gako-sortan gordetzen du, inoiz ez fitxategian:
fitxategiak izena besterik ez du ematen, beraz bilduma bat bere pasahitz eta tokenik gabe parteka daiteke. Gako-sortarik
gabe, jarri sekretuaren balioa `.env` fitxategian izen berarekin.

## Historia

Bidalitako eskaera bakoitza itzuli zitzaionarekin batera gordetzen da. *Historia...* aukerak zerrendatzen ditu;
iragazkiak bertan idatzitakoa duten lerroak mantentzen ditu. `Enter`-ek eskaera bat bidali zen bezala irekitzen du,
gorde gabe, bere erantzuna erakutsita; `F3`-k erantzuna erakusten du; `Del`-ek sarrera ezabatzen du. *Garbitu historia* aukerak, *Aukerak > Ezarpenak* ataleko *Abiaraztea* orrian, abiarazte bakoitzean husten du, Navigatorren beraren historiak husten dituen bezala.

## Paneletan

*Metodoa* zutabeak, *Zutabeen ezarpenak* atalean markatuta, eskaera bakoitzaren metodoa erakusten du haren izenaren
ondoan. `.bru` fitxategi batean eskuineko klik eginez gero, *Ireki API bezeroan* eta *Kopiatu cURL gisa* eskaintzen
dira, eskaera idatzita dagoen bezala.

## Ezarpenak

*Aukerak > Ezarpenak > API bezeroa* orrian daude denbora-muga, birbideraketei jarraitzen zaien eta ziurtagiriak
egiaztatzen diren, irakurtzen den erantzun-gorputz handiena, historiak zenbat eskaera gordetzen dituen, eta `.bru`
fitxategi batean `Enter`-ek hemen irekitzen duen. Osagarriak `httpx` behar du; hura gabe ez da ezer bidaltzen, eta
eskaeraren leihoak esaten du zer instalatu behar den.
