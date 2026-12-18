# PDF-tól

PDF-tólin vinna með PDF-skrárnar sem eru valdar á spjaldinu: merktar skrár, eða þá sem bendillinn er á. Þau eru í
`Tól > Viðbætur > PDF-tól`; *Snúa síðum* og *Draga út síður* eru einnig í hægrismellivalmynd PDF-skrár (undir
*Viðbætur*).

Hver ný skrá fer við hlið frumritsins, í sömu möppu, og aldrei er skrifað yfir skrá sem fyrir er: nafn sem er þegar í
notkun fær númer, eins og `merged (2).pdf`. Eina undantekningin er *Snúa síðum* með *Skipta út frumritinu*. Skrá er
skrifuð í heild eða alls ekki, og löng aðgerð sýnir framvindu sína og hægt er að stöðva hana.

## Sameina

`Sameina...` setur síður valinna PDF-skráa (tveggja eða fleiri) hverja á eftir annarri í nýja skrá. Glugginn telur þær
upp í þeirri röð sem síður þeirra munu fylgja: færðu skrá með *Færa upp* og *Færa niður*, og gefðu nýju skránni nafn
(`merged.pdf` í fyrstu).

## Skipta í síður

Hver síða hverrar valinnar PDF-skrár verður að sérstakri skrá: `report.pdf` gefur `report-001.pdf`, `report-002.pdf`
og svo framvegis.

## Draga út síður

Spyr hvaða síður, og skrifar þær síðan, í þeirri röð sem þær eru tilgreindar, í nýja skrá sem er nefnd eftir þeim:
`report-p1-3,5.pdf`. Síður eru tilgreindar eins og í prentglugga: `1-3, 5, 8-` eru síður 1 til 3, síða 5 og frá síðu
8 til enda; `3,1` setur síðu 3 á undan síðu 1.

## Snúa síðum

Spyr hvaða síður (allar í fyrstu) og í hvaða átt: 90 gráður réttsælis, 180 gráður eða 90 gráður rangsælis.
Niðurstaðan fer í `report-rotated.pdf`, eða, með *Skipta út frumritinu*, yfir skrána sjálfa.

## Dulkóða og afkóða

`Dulkóða...` biður tvisvar um lykilorð og skrifar `report-encrypted.pdf`, sem biður um það lykilorð þegar hún er
opnuð. Notað er AES-256 þegar Python-pakkinn `cryptography` er uppsettur; án hans er veikara RC4 notað og þér er sagt
frá því.

`Afkóða...` biður um lykilorð valinna dulkóðaðra PDF-skráa og skrifar `report-decrypted.pdf` án lykilorðs.

Ekki er hægt að sameina, skipta, draga síður út úr eða snúa PDF-skrá sem þarf lykilorð: afkóðaðu hana fyrst.
