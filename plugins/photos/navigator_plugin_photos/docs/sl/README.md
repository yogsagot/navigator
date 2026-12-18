# Fotografije

Vtičnik photos na ploščah prikazuje, kar pove EXIF slike, preimenuje slike po tem, kdaj so bile posnete, in
preoblikuje veliko slik hkrati. Potrebuje Pillow, Pythonovo knjižnico za slike (`pip install Pillow`); brez nje so
ukazi sivi in povedo, zakaj.

## Na ploščah

Okno *Nastavitev stolpcev* (`Alt+K`) ima za podroben pogled tri stolpce, na začetku izklopljene:

| Stolpec | Kaj prikazuje |
|---|---|
| *Posneto* | Kdaj je bila slika posneta, kot je zapisal fotoaparat |
| *Fotoaparat* | Znamko in model fotoaparata |
| *Piksli* | Njeno širino in višino, tako kot se vidi (slika, ki jo je fotoaparat zapisal kot zasukano, je prikazana zasukana) |

`Alt+B` (vrstni red razvrščanja) ima *po datumu zajema*: slike od najstarejše naprej, nato datoteke, ki ne povedo,
kdaj so bile posnete.

Slike se berejo le, kadar je prikazan eden od teh stolpcev ali je plošča razvrščena po datumu zajema, zato mapa, v
kateri jih ne uporabljate, ne stane ničesar. Berejo se slike JPEG, TIFF, PNG, WebP in (z Pillowovimi vtičniki zanje)
HEIC in AVIF.

## Preimenovanje po datumu zajema

Označite slike in izberite `Orodja > Vtičniki > Fotografije (EXIF) > Preimenuj po datumu zajema...` ali isti vnos v
kontekstnem meniju slike (pod *Vtičniki*). Odpre se okno za množično preimenovanje (`Alt+A`), v katerem je čas vsake
slike datum, ko je bila posneta, maska imena pa `[Y]-[M]-[D]_[h][m][s]`, tako da `IMG_4021.jpg` postane
`2026-07-14_183302.jpg`. Vse, kar okno zmore, je na voljo: spremenite masko (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), oglejte
si vsako novo ime, preden se karkoli preimenuje, in razveljavite preimenovanje s `Ctrl+Z`. Slika, ki ne pove, kdaj je
bila posneta, uporabi čas svoje datoteke.

Maska, s katero ste tu začeli, se ne ohrani kot lastna maska okna: naslednji `Alt+A` začne s tisto, ki ste jo tam
uporabili nazadnje.

## Preoblikovanje slik

Označite slike in izberite `Orodja > Vtičniki > Fotografije (EXIF) > Preoblikuj slike...`:

| Izbira | Kaj naredi |
|---|---|
| *Zavrti pokončno* | Zavrti vsako sliko tako, kot jo je po zapisu fotoaparata imel v rokah, da je povsod prikazana pravilno obrnjena |
| *Pomanjšaj* | Pomanjša sliko, katere daljša stranica ima več pikslov od podanega števila; manjša ostane, kakršna je |
| *Odstrani metapodatke* | Izpusti EXIF (fotoaparat, nastavitve, kraj, kjer je bila posneta) in barvni profil. To naredite pred deljenjem slik |
| *Ohrani čase datotek* | Nove datoteke obdržijo čase spremembe izvirnikov |
| *Format datoteke* | Shrani kot JPEG, PNG, WebP ali TIFF ali vsako v njenem lastnem formatu |
| *Kakovost* | Za JPEG in WebP: 95 se od izvirnika komaj loči, nižja je manjša |
| *Zapiši* | Čez izvirnike ali kot nove datoteke, katerih imenom je dodana pripona (`photo_edited.jpg`) |

Vnovično shranjevanje JPEG vsakič nekoliko zmanjša kakovost, karkoli je izbrano. Pretvorba v drug format zapiše novo
datoteko (`photo.png`) in pusti izvirnik. Vsaka slika se zapiše v celoti ali pa sploh ne: tista, ki ne uspe, je
navedena na koncu, ostale pa so narejene.
