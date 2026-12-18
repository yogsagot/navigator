# FTP

Vtičnik FTP odpre na plošči datoteke strežnika FTP ali FTPS: po njih lahko brskate, jih prikažete in urejate ter jih
z `F5` kopirate noter in ven. Ničesar ni treba namestiti: FTP je del Pythona.

## Odpiranje strežnika

`Orodja > Povezava > FTP...` (ali *FTP* pod *Povezava* v seznamu `Alt+F1`/`Alt+F2`) odpre upravitelja povezav, kot
ga imajo drugi protokoli (stran *Povezave* v Pomoči), z eno vrstico več:

- *Šifriraj s TLS (FTPS)*: če je označeno, gresta seja in podatki prek TLS (`ftps://`); če ni, navaden FTP
  (`ftp://`). Nova povezava se začne neoznačena.

Če *Uporabnik* ostane prazen, se prijavi kot anonimni uporabnik. Geslo se vpraša, kadar ga strežnik zahteva, in ga
je mogoče hraniti v zbirki ključev namizja.

Iz ukazne vrstice: `nav ftp://user@host/dir` ali `nav ftps://host/`.

## Kaj deluje

Izpis, prikaz, urejanje, kopiranje noter in ven, ustvarjanje map, preimenovanje, brisanje in spreminjanje dovoljenj
delujejo kot na disku. Strežnik, ki svoje datoteke izpiše z `MLSD`, da njihove točne čase; `LIST` starejšega
strežnika se prebere, kakor se pač da. Povezava, ki jo strežnik prekine, se vzpostavi znova.
