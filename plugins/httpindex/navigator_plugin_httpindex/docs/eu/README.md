# HTTP karpetak

HTTP karpetak osagarriak web zerbitzari baten karpeta-zerrenda panel batean irekitzen du: Apache, nginx, lighttpd, Caddy edo `python -m http.server` karpeta batetik sortzen dituzten orriak, hala nola banaketa baten ispilua, konpilazio-zerbitzari baten deskargak edo lankide baten karpeta partekatua. Haien fitxategiak karpeta batenak bezala zerrendatzen dira. `F3` teklak bat ikusten du, `F5` teklak fitxategiak handik beste panelera kopiatzen ditu, eta `Enter` teklak karpeta batean sartzen da.

## Bat irekitzea

- `Tresnak > Esteka > HTTP karpeta...` aukera, edo `Alt+F1`/`Alt+F2` zerrendako *Esteka* zatiko *HTTP karpeta...* aukera:
  idatzi helbidea, adibidez `https://mirror.example.org/pub/`.
- Komando-lerroan, abiaraztean: `nav https://mirror.example.org/pub/`.

`Alt+H` teklak (Deskonektatu) ixten du, beste edozein konexio bezala.

## Zer erakusten den

Izenak orriaren esteketatik datoz: karpeta horretako zerbaiterako esteka bakoitza sarrera bat da, eta `/` batez amaitzen dena karpeta bat. Beste nonbaiterako estekak, orriaren ordenatze-estekak eta haren karpeta gurasoa kanpoan uzten dira. Ordua eta tamaina orriak erakusten dituenak dira. Zerbitzari askok tamaina biribiltzen dute (`12K`), beraz panelaren tamainak gutxi gorabeherakoak izan daitezke; ikustean edo kopiatzean erabiltzen den tamaina zerbitzariaren tamaina zehatza da.

`F3` teklak fitxategi handi bat zatika irakurtzen du zerbitzariak uzten duenean, fitxategi handi bat berehala ireki dadin. Bestela, fitxategia osorik ekartzen da lehenik. Ezin da ezer idatzi: panelera kopiatzea, ezabatzea, izena aldatzea eta karpetak sortzea grisez agertzen dira.

## Pasahitzak

Pasahitza eskatzen duen zerbitzari batek erabiltzaile-izen bat behar du helbidean: `https://ann@files.example.org/private/`. Orduan Navigator-ek pasahitza galdetzen du, eta *Gorde gako-sortan* aukerak mahaigaineko gako-sortan gordetzen du. Zerbitzari horri bakarrik bidaltzen zaio, eta ez zaio pasatzen zerbitzariak birbideratzen duen tokiari.

Pasahitza behar duen edozertarako, hobetsi `https://` helbideak: `http://` bidez pasahitza zifratu gabe doa.
