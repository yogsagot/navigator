# Klienti API

![Një kërkesë në klientin API: metoda dhe URL-ja, mjedisi, faqet e kërkesës dhe JSON-i që u kthye](shots/api-request.svg)

Klienti API dërgon kërkesa HTTP dhe tregon se çfarë kthehet, ashtu si Postman dhe Bruno. Kërkesat i mban ashtu si
Bruno: një **koleksion** është një dosje që përmban një skedar `bruno.json`, dhe çdo kërkesë është një skedar teksti
`.bru` brenda saj, kështu që një koleksion mund të shfletohet në një panel, të mbahet në git dhe të hapet edhe në Bruno.

`Enter` mbi një skedar `.bru` e hap kërkesën në dritaren e saj. Pjesa tjetër është te *Mjetet > Shtojcat > Klienti
API*:

| Zëri | Çfarë bën |
|---|---|
| *Kërkesë e re...* | Një kërkesë në dosjen e panelit, me emër të dhënë në një kuti. Një dosje që nuk është në asnjë koleksion bëhet koleksion |
| *Importo cURL...* | Një komandë `curl`, e ngjitur, e hapur si kërkesë e re |
| *Importo Postman...* | Një koleksion Postman (v2.1) i kthyer në koleksion në një dosje të re brenda dosjes së panelit |
| *Importo OpenAPI...* | Një dokument OpenAPI 3 (JSON ose YAML) i kthyer në koleksion: një kërkesë për çdo veprim, një dosje për çdo etiketë, një mjedis për çdo server |
| *Mjediset...* | Mjediset e koleksionit ku ndodhet paneli |
| *Historiku...* | Çfarë është dërguar, më të rejat së pari |

## Dritarja e kërkesës

Rreshti i sipërm mban metodën, URL-në dhe *Dërgo*; rreshti poshtë tij, **mjedisin** nga i cili plotësohen
`{{variables}}` e kërkesës. Poshtë tyre janë faqet e kërkesës:

- *Parametrat*: pyetësori. Ndjek URL-në, dhe URL-ja ndjek atë.
- *Krerët*: krerët e vetë kërkesës. Ata të dosjeve të saj dhe të koleksionit (`folder.bru`, `collection.bru`) shtohen
  kur ajo dërgohet, dhe të kërkesës kanë përparësi.
- *Trupi*: lloji i tij -- asnjë, JSON, tekst, XML, një formular i koduar si URL ose një formular multipart -- dhe teksti
  i tij, në redaktues, ose fushat e tij. Një fushë multipart vlera e së cilës është `@file(path)` dërgon atë skedar.
- *Vërtetimi*: asnjë, *inherit* (ai i dosjes ose i koleksionit), Basic, Bearer, një çelës API në një krye ose në
  pyetësor, ose kredenciale klienti OAuth2, tokeni i të cilave merret një herë dhe mbahet derisa të skadojë.
- *Variablat*: variablat e vetë kërkesës.

Në një faqe me rreshta, `Ins` shton një, `Enter` e redakton, `Del` e fshin dhe `Space` e kalon midis të dërguarit dhe
të mbajturit pa u dërguar, ashtu si butonat pranë listës.

Poshtë faqeve është ajo që u kthye: gjendja, koha që u desh dhe madhësia, pastaj trupi -- JSON-i i dhëmbëzuar dhe i
ngjyrosur, Markdown-i dhe HTML-ja të shfaqura ashtu si i shfaq `F3` -- dhe krerët. Një variabël që nuk e cakton asgjë
emërtohet pranë mjedisit dhe dërgohet ashtu siç është shkruar.

| Tasti | Çfarë bën |
|---|---|
| `Ctrl+Enter` | Dërgon kërkesën. *Kërkesa > Ndalo* e ndalon |
| `F2` | Ruan kërkesën në skedarin e saj `.bru`. Një kërkesë që nuk është ruajtur kurrë kërkon një emër |
| `F3` | Trupi i përgjigjes në një dritare shikuesi |
| `Shift+F3` | Një trup JSON si pema e të dhënave e `F3` |
| `Shift+F2` | Ruan trupin e përgjigjes në një skedar |

*Kërkesa > Kopjo si cURL* e vendos kërkesën në kujtesën e fragmenteve si një komandë `curl`, me variablat e plotësuara
dhe vërtetimin e shtuar. Ruajtja mban atë që dritarja nuk e tregon: një koleksion i bërë në Bruno ruan skriptet dhe
testet e tij, të cilat klienti API nuk i ekzekuton.

## Variablat dhe mjediset

`{{name}}` në URL, në një krye, në një fushë ose në trup plotësohet kur dërgohet kërkesa, nga i pari prej këtyre që e
cakton: variablat e vetë kërkesës, ato të dosjeve të saj (më e afërta e para), mjedisi i zgjedhur, pastaj ato të vetë
koleksionit. `{{process.env.NAME}}` lexon skedarin `.env` pranë `bruno.json`, pastaj mjedisin e vetë Navigator-it.

*Mjediset...* liston mjediset e koleksionit (`environments/NAME.bru`) dhe variablat e secilit. Një variabël e shënuar
*Sekret* e mban vlerën e saj në mbajtësen e çelësave të desktopit, kurrë në skedar: skedari vetëm e emërton, kështu që
një koleksion mund të ndahet pa fjalëkalimet dhe tokenet e tij. Pa mbajtëse çelësash, vendoseni vlerën e një sekreti
në skedarin `.env` me të njëjtin emër.

## Historiku

Çdo kërkesë e dërguar mbahet bashkë me atë që mori si përgjigje. *Historiku...* i liston ato; filtri mban rreshtat që
përmbajnë atë që shkruhet në të. `Enter` hap një kërkesë ashtu siç u dërgua, të paruajtur, me përgjigjen e shfaqur;
`F3` tregon përgjigjen; `Del` fshin hyrjen. *Pastro historikun*, në faqen *Nisja* të *Opsione > Cilësimet*, e zbraz në çdo nisje, ashtu si zbraz edhe historikët e vetë Navigator-it.

## Në panele

Kolona *Metoda*, e shënuar te *Cilësimi i kolonave*, tregon metodën e çdo kërkese pranë emrit të saj. Një klikim i
djathtë mbi një skedar `.bru` ofron *Hap në klientin API* dhe *Kopjo si cURL*, kërkesën ashtu siç është shkruar.

## Cilësimet

*Opsione > Cilësimet > Klienti API* ka afatin, nëse ridrejtimet ndiqen dhe certifikatat kontrollohen, trupin më të
madh të përgjigjes që lexohet, sa kërkesa mban historiku, dhe nëse `Enter` mbi një skedar `.bru` e hap atë këtu.
Shtojca ka nevojë për `httpx`; pa të nuk dërgohet asgjë, dhe dritarja e kërkesës tregon se çfarë duhet instaluar.
