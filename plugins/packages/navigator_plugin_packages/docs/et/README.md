# Paketid

Plugin packages ütleb, millisest paigaldatud paketist fail pärineb, ja laseb sirvida, mida iga pakett paigaldas. See loeb süsteemi enda paketiandmebaasi: Debianis ja Ubuntus dpkg oma, Archis pacmani oma, Fedoras ja openSUSE-s rpm-i oma.

## Veerg Pakett

Dialoogis *Veergude seadistus* (`Alt+K`) on detailse vaate jaoks veerg *Pakett*, mis on alguses väljas: pakett, mis iga faili paigaldas. Failid, mida ükski pakett ei paigaldanud, ja kataloogid, mida mitu paketti jagavad, ei näita midagi. `Alt+B` (järjestus) pakub valikut *paketi järgi*.

Kui veergu esimest korda näidatakse, loetakse paketiandmebaas taustal, mis võtab paljude pakettidega süsteemis mõne sekundi; veerg täitub, kui see on valmis. Uuesti loetakse seda ainult pärast pakettide paigaldamist või eemaldamist.

## Selle faili pakett

*Selle faili pakett* faili paremklõpsumenüüs (all *Pluginad*) ütleb, milline pakett faili paigaldas, koos paketi versiooniga, ja pakub kõigi selle paketi failide loetlemist otsinguloendina, et neid vaadata või kopeerida; `..` viib tagasi kataloogi.

Süsteemis, kus `/bin` on link kataloogile `/usr/bin`, leitakse fail, ükskõik kumma kahest teest selle pakett loetles.

## Paigaldatud paketid

`Tööriistad > Ühendus > Paigaldatud paketid...` või aadress `pkg:///` avab paneeli kõigi paigaldatud pakettidega, igaühel juures paigaldatud suurus. Paketi sees on failid, mille see paigaldas, oma kataloogides, nii nagu need praegu kettal on: `F3` näitab ühte ja `F5` kopeerib selle välja. Seal ei saa midagi muuta.

Selles paneelis viib paremklõpsumenüü (all *Pluginad*) käsk *Mine faili juurde kettal* paneeli faili juurde sinna, kus see tegelikult asub.
