# FTP

FTP osagarriak FTP edo FTPS zerbitzari baten fitxategiak panel batean irekitzen ditu: arakatu ditzakezu, fitxategiak ikusi eta editatu, eta barrura eta kanpora kopiatu `F5` teklarekin. Ez du ezer instalatzea behar: FTP Python-en parte da.

## Zerbitzari bat irekitzea

`Tresnak > Esteka > FTP...` aukerak (edo `Alt+F1`/`Alt+F2` zerrendako *Esteka* zatiko *FTP* aukerak) beste protokoloen antzeko esteka-kudeatzaile bat irekitzen du (Laguntzaren *Konexioak* orria), lerro bat gehiagorekin:

- *Zifratu TLS bidez (FTPS)*: markatuta, saioa eta datuak TLS bidez doaz (`ftps://`); markatu gabe, FTP arrunta
  (`ftp://`). Esteka berri bat markatu gabe hasten da.

*Erabiltz.* hutsik uzten bada, saioa anonimo gisa hasten da. Pasahitza zerbitzariak eskatzen duenean galdetzen da, eta mahaigainaren gako-sortan gorde daiteke.

Komando-lerrotik: `nav ftp://user@host/dir` edo `nav ftps://host/`.

## Zer dabilen

Zerrendatzea, ikustea, editatzea, barrura eta kanpora kopiatzea, karpetak sortzea, izena aldatzea, ezabatzea eta baimenak aldatzea diskoan bezala dabiltza. Bere fitxategiak `MLSD` bidez zerrendatzen dituen zerbitzariak haien ordu zehatzak ematen ditu; zaharrago baten `LIST` ahal den ondoen irakurtzen da. Zerbitzariak eteten duen konexioa berriro egiten da.
