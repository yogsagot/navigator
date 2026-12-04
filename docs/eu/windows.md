# Leihoak

Fitxategi-kudeatzaileak, ikustailak, editoreak eta tresnak mahaigaineko beren leiho batean irekitzen dira.
*Leihoa* menuak antolatzen ditu.

## Leihoekin lan egitea

| Tekla | Zer egiten duen |
|---|---|
| `F9` | Hurrengo leihora joaten da |
| `Shift+F9` | Aurreko leihora joaten da |
| `Alt+0` | Leihoak zerrendatzen ditu |
| `Alt+Z` | Leihoa mahaigain osora handitzen du, eta itzultzen du |
| `Ctrl+F5` | Leihoa geziekin mugitzen du, edo `Shift` eta geziekin tamaina aldatzen dio; `Enter` teklak hor uzten du, `Esc` teklak lehengoratzen du |
| `Ctrl+F4` | Leihoa ixten du |

*Leihoa > Lauza* eta *Kaskada* aukerek leiho guztiak batera antolatzen dituzte, eta *Itxi denak* aukerak guztiak
ixten ditu. Saguarekin, arrastatu leihoa goiko ertzetik, aldatu tamaina beheko eskuineko izkinatik, eta egin klik
leiho batean aurrera ekartzeko.

Leiho bakoitzak zenbaki bat du, leiho-zerrendan erakusten dena.

## Testu bakarraren bi ikuspegi

*Leihoa > Ikuspegi berria* aukerak, edo *Editorea > Fitxategia > Ikuspegi berria* aukerak, aurreko planoko
editorearen testuaren gainean bigarren leiho bat irekitzen du. Biek testu bera erakusten dute: batean idazten
duzuna bestean ageri da, eta desegite-historia eta gordetze bera partekatzen dituzte. Bakoitzak bere kurtsorea,
korritzea eta blokea ditu, beraz fitxategi luze baten bi lekutan lan egin dezakezu aldi berean.

## Atzeko planoko eragiketak

Kopiatze, mugitze edo ezabatze bat atzeko planora bidal daiteke bere aurrerapen-koadroko *Atzealdea* aukerarekin.
Orduan menu-barrako ehunekoak zenbat falta den erakusten du, eta `?` batek erantzun baten zain dagoela. *Leihoa >
Atzeko planoko eragiketa* aukerak, edo ehunekoan klik batek, aurrerapen-koadroa berriro ekartzen du; eragiketa bat
baino gehiago martxan badaude, lehenik zerrendatzen ditu, zaharrena lehen, kurtsorea erantzun baten zain dagoen
batean duela.

## Mahaigaina gordetzea

*Aukerak > Gorde mahaigaina* aukerak irekita dauden leihoak gordetzen ditu: fitxategi-kudeatzaile bakoitza bere
panelen karpeta, ikuspegi eta ordenarekin, editore bakoitza bere fitxategi eta lekuarekin, ikustaile bakoitza bere
fitxategi eta lekuarekin, taula bakoitza bere erregistroarekin, zuhaitz-leihoa, Bolumenak leihoa, kalkulagailua,
egutegia, eta leiho bakoitza non dagoen. *Aukerak > Kargatu mahaigaina* aukerak orain irekita dauden leihoak ixten
ditu eta gordeak jartzen ditu berriro; panel aktiboa orain dagoen karpetan geratzen da, [Abiaraztea](settings.md#abiaraztea)
ezarpen-orrian *Mantendu karpeta* markatuta ez badago. Hor *Gorde mahaigaina automatikoki* markatuta dagoenean,
mahaigaina irtetean gordetzen da eta hurrengo abiaraztean berriro jartzen da; [komando-lerroan](command-line.md)
emandako karpetek gordeak gainditzen dituzte.

## Leiho-zerrenda

`Alt+0` teklak, edo *Leihoa > Zerrenda* aukerak, irekita dauden leihoak zerrendatzen ditu, aurreko planokoa lehen.

![Leiho-kudeatzailea koadroak lau leiho zerrendatzen ditu: editore bat, ikustaile bat, kalkulagailua eta fitxategi-kudeatzailea](shots/window-list.svg)

- *OK* aukerak, edo `Enter` teklak, kurtsorearen azpiko leihora joaten da.
- Zifra batek zenbaki hori duen leihora zuzenean joaten da.
- *Itxi* aukerak kurtsorearen azpiko leihoa ixten du. Zerrenda irekita jarraitzen du, hainbat itxi ahal izateko.
- *Utzi* aukerak dena dagoen bezala uzten du.

## Komando-paleta

`Alt+Shift+P` teklak, edo `≡` menuko *Komando-paleta* aukerak, zauden lekuan aplikatzen den komando guztiak
zerrendatzen ditu: menuetako sarrerak, aktibo dagoen leihoarenak barne, eta tekla batek soilik exekutatzen dituen
komandoak. Bakoitza bere teklarekin erakusten da, eta orain exekutatu ezin dena grisez.

![Komando-paleta, 'copy' idatzita eta bat datozen hiru komandoak](shots/command-palette.svg)

Idatzi komando baten zenbait letra, ordenan, zerrenda murrizteko. `Enter` teklak kurtsorearen azpiko komandoa
exekutatzen du, eta `Esc` teklak zerrenda ixten du.
