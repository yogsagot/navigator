# Að vinna sem root

Þegar skrefi á disknum þínum er hafnað vegna þess að þig vantar heimild getur Navigator gert það aftur sem root.
Það biður um lykilorðið þitt í gegnum `sudo`, eða lætur `pkexec` spyrja. Lykilorðið er ekki geymt, en root-aðgangur
helst opinn í nokkrar mínútur eftir síðasta skref hans, og lokast þegar Navigator hættir.

## Spurningin Sem root

Þegar afritun, flutningi, eyðingu, endurnefningu, gerð möppu eða tengils, eigindabreytingu, vistun í ritlinum eða
lestri skráar er hafnað býður skilaboðin upp á *Sem root*: við hlið *Sleppa* og *Hætta við* þegar fleiri skrár eru
eftir til að halda áfram með, eins og í afritun eða eyðingu, og við hlið *Hætta við* einnar annars. Veldu það,
gefðu lykilorðið þitt og skrefið er gert aftur sem root -- og eins hvert síðara skref sömu aðgerðar, án þess að
spyrja aftur.

Að fara inn í möppu sem þú mátt ekki lesa spyr sömu spurningar. Sé henni svarað telur spjaldið möppuna upp sem
root: slóð hennar er sýnd sem `root:///path`, og afritun, eyðing, skoðun, ritun og annað virkar þar eins og
annars staðar. Skipanir sem myndu keyra sem þú frekar en sem root, svo sem *Í spjald* og *Sýna harða tengla*,
eru gráar þar. Að fara upp í möppu sem þú mátt lesa færir spjaldið aftur á diskinn.

## Root-aðgangur

*Tól > Fá root-aðgang* biður um lykilorðið einu sinni og heldur root-aðganginum opnum: þar til honum er lokað
opnast mappa sem þú mátt ekki lesa sem root án þess að spyrja, og [skipanaglugginn](console.md) keyrir root-skel
sem fylgir spjaldinu. Meðan hann er opinn er *ROOT* sýnt á valmyndastikunni við hlið klukkunnar, og á
lyklastikunni þegar valmyndastikan er falin eða skipanaglugginn er sýndur.

*Tól > Loka root-aðgangi* -- sama atriðið, endurnefnt meðan root-aðgangur er opinn -- eða smellur á *ROOT* lokar
honum: spjöldin sem voru að vafra sem root fara aftur á diskinn, og skipanaglugginn fer aftur í þína eigin skel.

Root-aðgangur lokast líka af sjálfu sér eftir að hann hefur ekki verið notaður um stund, og alltaf þegar
Navigator hættir.

## Stillingar

Á síðunni [Kerfi](settings.md#kerfi) í stillingunum:

- *Root-aðgangur* velur hvernig á að verða root: *Sjálfvirkt* notar `sudo`, annars `pkexec`; *sudo* og *pkexec*
  nota það eina; *Aldrei bjóða* slekkur á því. Með *Aldrei bjóða*, eða þegar hvorugt forritið er uppsett, býður
  ekkert upp á *Sem root*.
- *Halda root opnu* er fjöldi mínútna sem root-aðgangur helst opinn eftir síðasta skref hans. Með `0` lokast
  hann um leið og hver aðgerð endar.

Þegar Navigator er þegar keyrður sem root er ekkert í boði: hvert skref er root.
