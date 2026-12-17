# Dokumendid

Plugin documents laseb F3-l lugeda raamatuid, kontoridokumente, märkmikke, reStructuredTexti ja PDF-e. Need avanevad
vaaturi vaates *Märgistuse vaade*, paigutatuna nagu HTML-leht: pealkirjad, lõigud, loendid, kastimärkidega joonistatud
tabelid ja lingid, mida saab järgida. `Shift+F3` või `Vaata > Märgistuse vaade` viib tagasi faili enda baitide juurde.

| Failid | Mida näidatakse |
|---|---|
| `.epub` | EPUB-raamat: selle pealkiri, siis kõik peatükid lugemise järjekorras |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Wordi dokument: pealkirjad, nummerdatud ja täpploendid, tabelid, paks ja kaldkiri, lingid, siis joonealused märkused ja lõpumärkused |
| `.odt`, `.ott` | OpenDocumenti tekst: pealkirjad, loendid, tabelid, lingid, siis märkused |
| `.ods`, `.ots` | OpenDocumenti arvutustabel: iga leht on pealkiri ja tabel sellest, mida selle lahtrid näitavad, kuni 2000 rida ja 256 veergu |
| `.odp`, `.otp` | OpenDocumenti esitlus: iga slaid on pealkiri ja selle tekst |
| `.fb2`, `.fb2.zip` | FictionBooki raamat: pealkiri, autorid, annotatsioon, siis selle peatükid, luuletused ja epigraafid |
| `.ipynb` | Jupyteri märkmik: selle Markdowni lahtrid, iga koodilahter tuuma keele järgi värvitud, ja see, mida lahter väljastas |
| `.rst`, `.rest` | reStructuredTexti leht: jaotised, loendid, tabelid, literaalplokid ja lingid, docutilsi loetud |
| `.pdf` | PDF-i tekst lehekülg haaval, pypdf-i loetud. Pildid jäetakse välja ja `F7` ei leia PDF-i teksti, mis on faili sisse pakitud |

Seda, mida tekstitöötlusprogramm paigutab – fonte, leheküljepiire, pilte, veerge –, ei näidata; pilt on selle
kirjeldus nurksulgudes, kui tal see on. Avaneb kuni 64 MiB suurune fail; loetakse ainult selle teksti.

Fail, mis pole see, mida selle nimi ütleb, või mis on rikutud, avaneb lehena, mis ütleb põhjuse. Samuti dokument, mis
on krüptitud, või dokument, mille osad lahtipakituna oleksid palju suuremad kui fail ise.

## Seaded

*Valikud > Seaded > Dokumendid* määrab, kas F3 renderdab reStructuredTexti ja PDF-i ning milliseid failinimesid kumbki
võtab, maskidena, mis on eraldatud märgiga `;`. Väljalülitatud vorming avaneb faili enda tekstina. Muudatused kehtivad
alates järgmisest failist, mille F3 avab.
