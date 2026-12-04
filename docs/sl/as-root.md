# Delo kot root

Kadar je korak na vašem disku zavrnjen, ker nimate dovoljenja, ga lahko Navigator ponovi kot root. Geslo zahteva prek
`sudo` ali pa ga pusti zahtevati `pkexec`. Geslo se ne shrani, vendar dostop root ostane odprt še nekaj minut po
zadnjem koraku in se zapre, ko Navigator konča delo.

## Vprašanje Kot root

Kadar je zavrnjeno kopiranje, premikanje, brisanje, preimenovanje, ustvarjanje mape ali povezave, spreminjanje
atributov, shranjevanje v urejevalniku ali branje datoteke, sporočilo ponudi možnost *Kot root*: ob gumbih *Preskoči*
in *Prekliči*, kadar je treba nadaljevati še z drugimi datotekami, kot pri kopiranju ali brisanju, sicer pa samo ob
gumbu *Prekliči*. Izberite jo, vnesite geslo in korak se ponovi kot root -- tako kot vsak naslednji korak iste
operacije, brez ponovnega spraševanja.

Enako vprašanje se pojavi, ko vstopite v mapo, ki je ne smete brati. Če nanj odgovorite, plošča prikaže mapo kot
root: njena pot je prikazana kot `root:///path`, kopiranje, brisanje, ogledovanje, urejanje in vse drugo pa tam
deluje enako kot drugje. Ukazi, ki bi se izvedli kot vi in ne kot root, na primer *V ploščo* in *Pokaži trde
povezave*, so tam obarvani sivo. Če se povzpnete v mapo, ki jo smete brati, se plošča vrne na disk.

## Dostop root

*Orodja > Pridobi dostop root* vpraša za geslo enkrat in obdrži dostop root odprt: dokler ni zaprt, se mapa, ki je
ne smete brati, odpre kot root brez spraševanja, [konzola](console.md) pa zažene lupino root, ki sledi plošči. Medtem
ko je odprt, je ob uri v menijski vrstici prikazano *ROOT*, v vrstici tipk pa takrat, ko je menijska vrstica
skrita ali je prikazana konzola.

*Orodja > Zapri dostop root* -- isti ukaz, preimenovan, medtem ko je dostop root odprt -- ali klik na *ROOT* ga
zapre: plošče, ki so brskale kot root, se vrnejo na disk, konzola pa se vrne k vaši lupini.

Dostop root se zapre tudi sam, če ga nekaj časa ne uporabljate, in vedno, ko Navigator konča delo.

## Nastavitve

Na strani [Sistem](settings.md#sistem) v nastavitvah:

- *Dostop root* določa, kako postati root: *Samodejno* uporabi `sudo`, sicer `pkexec`; *sudo* in *pkexec* uporabita
  samo tistega; *Nikoli ne ponudi* ga izklopi. Pri možnosti *Nikoli ne ponudi* ali kadar ni nameščen noben od obeh
  programov, nič ne ponudi možnosti *Kot root*.
- *Drži root odprt* pove, koliko minut dostop root ostane odprt po zadnjem koraku. Pri `0` se zapre takoj, ko se
  konča posamezna operacija.

Če Navigator že poganjate kot root, se ne ponudi nič: vsak korak je že korak root.
