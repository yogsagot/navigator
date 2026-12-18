# PDF-tööriistad

PDF-tööriistad töötavad paneelis valitud PDF-failidega: märgitutega või sellega, mis on kursori all. Need asuvad menüüs `Tööriistad > Pluginad > PDF-tööriistad`; *Pööra lehti* ja *Eralda lehed* on ka PDF-i paremklõpsumenüüs (all *Pluginad*).

Iga uus fail läheb originaali kõrvale samasse kataloogi ja olemasolevat faili ei kirjutata kunagi üle: juba võetud nimi saab numbri, nagu `merged (2).pdf`. Ainus erand on *Pööra lehti* koos valikuga *Asenda originaal*. Fail kirjutatakse kas tervikuna või üldse mitte, ja pikk toiming näitab oma edenemist ning selle saab peatada.

## Ühenda

`Ühenda...` paneb valitud PDF-ide (kahe või enama) lehed üksteise järel uude faili. Kast loetleb need selles järjekorras, milles nende lehed järgnevad: liigutage üht nuppudega *Üles* ja *Alla* ning andke uuele failile nimi (alguses `merged.pdf`).

## Jaga lehtedeks

Iga valitud PDF-i iga leht saab omaette failiks: `report.pdf` annab `report-001.pdf`, `report-002.pdf` ja nii edasi.

## Eralda lehed

Küsib, millised lehed, ja kirjutab need antud järjekorras uude faili, mis saab nime nende järgi: `report-p1-3,5.pdf`. Lehed kirjutatakse nagu printimisdialoogis: `1-3, 5, 8-` tähendab lehti 1 kuni 3, lehte 5 ja lehest 8 kuni lõpuni; `3,1` paneb lehe 3 enne lehte 1.

## Pööra lehti

Küsib, millised lehed (alguses kõik) ja mis suunas: 90 kraadi päripäeva, 180 kraadi või 90 kraadi vastupäeva. Tulemus läheb faili `report-rotated.pdf` või valikuga *Asenda originaal* faili enda asemele.

## Krüpteeri ja dekrüpteeri

`Krüpteeri...` küsib parooli kaks korda ja kirjutab faili `report-encrypted.pdf`, mis avamisel seda parooli küsib. See kasutab AES-256, kui Pythoni pakett `cryptography` on paigaldatud; ilma selleta kasutatakse nõrgemat RC4-t ja sellest antakse teada.

`Dekrüpteeri...` küsib valitud krüpteeritud PDF-ide parooli ja kirjutab faili `report-decrypted.pdf` ilma paroolita.

Parooli nõudvat PDF-i ei saa ühendada, jagada, sellest lehti eraldada ega selle lehti pöörata: dekrüpteerige see kõigepealt.
