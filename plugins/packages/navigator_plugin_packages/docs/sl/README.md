# Paketi

Vtičnik packages pove, iz katerega nameščenega paketa izvira datoteka, in omogoča pregledovanje, kaj je namestil
posamezni paket. Bere sistemsko zbirko paketov: zbirko dpkg v Debianu in Ubuntuju, pacmana v Archu, rpm v Fedori in
openSUSE.

## Stolpec Paket

Okno *Nastavitev stolpcev* (`Alt+K`) ima za podroben pogled stolpec *Paket*, na začetku izklopljen: paket, ki je
namestil posamezno datoteko. Datoteke, ki jih ni namestil noben paket, in mape, ki si jih deli več paketov, ne prikažejo
ničesar. `Alt+B` (vrstni red razvrščanja) ima *po paketu*.

Ko je stolpec prvič prikazan, se zbirka paketov prebere v ozadju, kar v sistemu z veliko paketi traja nekaj sekund;
stolpec se zapolni, ko je branje končano. Ponovno se prebere le, ko so paketi nameščeni ali odstranjeni.

## Paket te datoteke

*Paket te datoteke* v kontekstnem meniju datoteke (pod *Vtičniki*) pove, kateri paket jo je namestil, skupaj z
njegovo različico, in ponudi, da vse datoteke tega paketa našteje kot rezultate iskanja, da jih lahko pregledate ali
kopirate; `..` se vrne v mapo.

V sistemu, kjer je `/bin` povezava na `/usr/bin`, je datoteka najdena, ne glede na to, katero od obeh poti je navedel
njen paket.

## Nameščeni paketi

`Orodja > Povezava > Nameščeni paketi...` ali naslov `pkg:///` odpre ploščo z vsemi nameščenimi paketi in njihovo
nameščeno velikostjo. V paketu so datoteke, ki jih je namestil, v svojih mapah, takšne, kot so zdaj na disku: `F3`
eno prikaže, `F5` pa jo kopira ven. Tam ni mogoče ničesar spremeniti.

Na tej plošči *Pojdi na datoteko na disku* v kontekstnem meniju (pod *Vtičniki*) premakne ploščo k datoteki tja, kjer
v resnici je.
