# SMB (Windows partekatzea)

SMB osagarriak Windows edo Samba partekatze baten fitxategiak panel batean irekitzen ditu: arakatu ditzakezu, fitxategiak ikusi eta editatu, eta barrura eta kanpora kopiatu `F5` teklarekin. Python-en `smbprotocol` paketea behar du, osagarria instalatzean berarekin instalatzen dena.

## Partekatze bat irekitzea

`Tresnak > Esteka > SMB (Windows partekatzea)...` aukerak (edo `Alt+F1`/`Alt+F2` zerrendako *Esteka* zatiko *SMB* aukerak) beste protokoloen antzeko esteka-kudeatzaile bat irekitzen du (Laguntzaren *Konexioak* orria). *Partekatzea/karpeta* lerroko lehen izena partekatzea da, eta haren ondoren datorrena barruko karpeta bat: `public/docs`. Hutsik utziz gero, panelak zerbitzariaren partekatzeak zerrendatzen ditu.

Pasahitza zerbitzariak eskatzen duenean galdetzen da, eta mahaigainaren gako-sortan gorde daiteke. *Erabiltz.* gabe, Navigator gonbidatu gisa konektatzen da, edo dagoeneko duzun Kerberos txartel batekin.

Komando-lerrotik: `nav smb://user@server/share/dir`.

## Zer dabilen

Zerrendatzea, ikustea, editatzea, barrura eta kanpora kopiatzea, karpetak sortzea, izena aldatzea eta ezabatzea diskoan bezala dabiltza. Windows-en baimenak ez dira erakusten ez aldatzen.
