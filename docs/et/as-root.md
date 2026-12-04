# Töö rootina

Kui samm teie kettal lükatakse tagasi, sest teil pole õigust, võib Navigator selle uuesti teha rootina. See küsib
teie parooli käsuga `sudo` või laseb küsida `pkexec`-il. Parooli ei hoita, kuid root-juurdepääs jääb pärast viimast
sammu mõneks minutiks avatuks ja sulgub, kui Navigator suletakse.

## Küsimus Rootina

Kui kopeerimine, teisaldamine, kustutamine, ümbernimetamine, kataloogi või lingi loomine, atribuutide muutmine,
salvestamine redaktoris või faili lugemine lükatakse tagasi, pakub teade valikut *Rootina*: nuppude *Vahele* ja
*Loobu* kõrval, kui jätkamiseks on veel faile, nagu kopeerimisel või kustutamisel, ja ainult nupu *Loobu* kõrval
muidu. Valige see, andke oma parool ja samm tehakse uuesti rootina -- ja nii ka iga selle toimingu hilisem samm,
uuesti küsimata.

Sama küsimuse esitab kataloogi sisenemine, mida te lugeda ei tohi. Vastamisel loetleb paneel kataloogi rootina: selle
tee on näha kujul `root:///path` ning kopeerimine, kustutamine, vaatamine, redigeerimine ja muu toimivad seal nagu
mujalgi. Käsud, mis töötaksid teie, mitte root-kasutajana, näiteks *Paneelile* ja *Näita kõvalinke*, on seal hallina.
Ülespoole minek kataloogi, mida te lugeda tohite, viib paneeli tagasi kettale.

## Root-juurdepääs

*Tööriistad > Ava root-juurdepääs* küsib parooli ühe korra ja hoiab root-juurdepääsu avatuna: kuni see on suletud,
avaneb kataloog, mida te lugeda ei tohi, rootina ilma küsimata, ja [konsool](console.md) käitab root-kesta, mis
järgib paneeli. Kui see on avatud, on menüüribal kella kõrval näha *ROOT* ning klahviribal, kui menüüriba on peidetud
või konsool nähtav.

*Tööriistad > Sulge root-juurdepääs* -- sama käsk, mis root-juurdepääsu ajal ümber nimetatakse -- või klõps märgil
*ROOT* sulgeb selle: paneelid, mis sirvisid rootina, lähevad tagasi kettale ja konsool läheb tagasi teie enda kesta.

Root-juurdepääs sulgub ka ise, kui seda pole mõnda aega kasutatud, ja alati, kui Navigator suletakse.

## Seaded

Seadete lehel [Süsteem](settings.md#süsteem):

- *Root-juurdepääs* valib, kuidas rooti saada: *Auto* kasutab `sudo`-d, muidu `pkexec`-i; *sudo* ja *pkexec*
  kasutavad ainult seda; *Ei paku* lülitab selle välja. Valikuga *Ei paku* või kui ühtegi programmi pole paigaldatud,
  ei paku miski valikut *Rootina*.
- *Root avatud jõudeolekus* on see, mitu minutit root-juurdepääs jääb pärast viimast sammu avatuks. Väärtusega `0`
  sulgub see kohe, kui iga toiming lõpeb.

Kui Navigatorit juba rootina käitate, ei paku miski midagi: iga samm on rooti oma.
