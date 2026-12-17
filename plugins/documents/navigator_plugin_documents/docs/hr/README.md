# Dokumenti

Dodatak documents omogućuje da F3 čita knjige, uredske dokumente, bilježnice, reStructuredText i PDF. Otvaraju se u
pregledniku u načinu *Iscrtani prikaz*, složeni kao HTML stranica: naslovi, odlomci, popisi, tablice iscrtane okvirnim
znakovima i poveznice koje možete slijediti. `Shift+F3`, ili `Pregled > Iscrtani prikaz`, vraća na vlastite bajtove
datoteke.

| Datoteke | Što se prikazuje |
|---|---|
| `.epub` | EPUB knjiga: njezin naslov, zatim svako poglavlje redom čitanja |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Word dokument: naslovi, numerirani i grafički popisi, tablice, podebljano i kurziv, poveznice, zatim fusnote i završne bilješke |
| `.odt`, `.ott` | OpenDocument tekst: naslovi, popisi, tablice, poveznice, zatim bilješke |
| `.ods`, `.ots` | OpenDocument proračunska tablica: svaki list kao naslov i tablica onoga što prikazuju njegove ćelije, najviše 2000 redaka i 256 stupaca |
| `.odp`, `.otp` | OpenDocument prezentacija: svaki slajd kao naslov i njegov tekst |
| `.fb2`, `.fb2.zip` | FictionBook knjiga: naslov, autori, sažetak, zatim njezina poglavlja, pjesme i epigrafi |
| `.ipynb` | Jupyter bilježnica: njezine Markdown ćelije, svaka ćelija koda obojena prema jeziku jezgre, i ono što je ćelija ispisala |
| `.rst`, `.rest` | reStructuredText stranica: odjeljci, popisi, tablice, doslovni blokovi i poveznice, koje čita docutils |
| `.pdf` | Tekst PDF-a, stranicu po stranicu, koji čita pypdf. Slike se izostavljaju, a `F7` ne nalazi tekst PDF-a, koji je zapakiran unutar datoteke |

Ono što raspoređuje program za obradu teksta – fontovi, prijelomi stranica, slike, stupci – ne prikazuje se; slika je
njezin opis u uglatim zagradama, ako ga ima. Otvara se datoteka do 64 MiB; čita se samo njezin tekst.

Datoteka koja nije ono što joj ime kaže, ili je oštećena, otvara se kao stranica koja kaže zašto. Isto vrijedi za
šifrirani dokument, ili dokument čiji bi se dijelovi raspakirali u daleko više nego što datoteka sadrži.

## Postavke

*Mogućnosti > Postavke > Dokumenti* određuje iscrtava li F3 reStructuredText i PDF te koje nazive datoteka svaki od
njih preuzima, kao maske odvojene znakom `;`. Isključeni format otvara se kao vlastiti tekst datoteke. Promjene
vrijede od sljedeće datoteke koju F3 otvori.
