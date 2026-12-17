# Dokumenti

Vtičnik documents omogoča, da F3 bere knjige, pisarniške dokumente, zvezke, reStructuredText in PDF. Odprejo se v pregledovalniku v načinu *Izrisan prikaz*, razporejeni tako kot stran HTML: naslovi, odstavki, seznami, tabele, narisane z znaki okvirjev, in povezave, ki jim lahko sledite. `Shift+F3` ali `Ogled > Izrisan prikaz` se vrne k lastnim bajtom datoteke.

| Datoteke | Kaj se prikaže |
|---|---|
| `.epub` | Knjiga EPUB: njen naslov, nato vsa poglavja v vrstnem redu branja |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Dokument Word: naslovi, oštevilčeni in označeni seznami, tabele, krepko in ležeče, povezave, nato sprotne opombe in končne opombe |
| `.odt`, `.ott` | Besedilo OpenDocument: naslovi, seznami, tabele, povezave, nato opombe |
| `.ods`, `.ots` | Preglednica OpenDocument: vsak list kot naslov in tabela tega, kar prikazujejo njegove celice, največ 2000 vrstic in 256 stolpcev |
| `.odp`, `.otp` | Predstavitev OpenDocument: vsaka prosojnica kot naslov in njeno besedilo |
| `.fb2`, `.fb2.zip` | Knjiga FictionBook: naslov, avtorji, povzetek, nato njena poglavja, pesmi in mota |
| `.ipynb` | Zvezek Jupyter: njegove celice Markdown, vsaka celica kode, obarvana v jeziku jedra, in to, kar je celica izpisala |
| `.rst`, `.rest` | Stran reStructuredText: razdelki, seznami, tabele, dobesedni bloki in povezave, bere jo docutils |
| `.pdf` | Besedilo PDF, stran za stranjo, bere ga pypdf. Slike so izpuščene, `F7` pa ne najde besedila PDF, ki je zapakirano v datoteki |

Kar razporedi urejevalnik besedil – pisave, prelomi strani, slike, stolpci –, se ne prikaže; slika je njen opis v oglatih oklepajih, kjer ga ima. Odpre se datoteka do 64 MiB; prebere se le njeno besedilo.

Datoteka, ki ni to, kar pravi njeno ime, ali je poškodovana, se odpre kot stran, ki pove, zakaj. Enako velja za dokument, ki je šifriran, ali za dokument, katerega deli bi se razpakirali v veliko več, kot vsebuje datoteka.

## Nastavitve

*Možnosti > Nastavitve > Dokumenti* določa, ali F3 izriše reStructuredText in PDF ter katera imena datotek prevzame vsak od njiju, kot maske, ločene z `;`. Izklopljen format se odpre kot lastno besedilo datoteke. Spremembe veljajo od naslednje datoteke, ki jo odpre F3.
