# SMB (skupna raba Windows)

Vtičnik SMB odpre na plošči datoteke skupne rabe Windows ali Samba: po njih lahko brskate, jih prikažete in urejate
ter jih z `F5` kopirate noter in ven. Potrebuje Pythonov paket `smbprotocol`, ki se namesti skupaj z vtičnikom.

## Odpiranje skupne rabe

`Orodja > Povezava > SMB (skupna raba Windows)...` (ali *SMB* pod *Povezava* v seznamu `Alt+F1`/`Alt+F2`) odpre
upravitelja povezav, kot ga imajo drugi protokoli (stran *Povezave* v Pomoči). Prvo ime v vrstici
*Skupna raba/mapa* je skupna raba, kar mu sledi, pa mapa v njej: `public/docs`. Če ostane prazna, plošča izpiše
skupne rabe strežnika.

Geslo se vpraša, kadar ga strežnik zahteva, in ga je mogoče hraniti v zbirki ključev namizja. Brez *Uporabnik* se
Navigator poveže kot gost ali s Kerberosovo vstopnico, ki jo že imate.

Iz ukazne vrstice: `nav smb://user@server/share/dir`.

## Kaj deluje

Izpis, prikaz, urejanje, kopiranje noter in ven, ustvarjanje map, preimenovanje in brisanje delujejo kot na disku.
Dovoljenja Windows se ne prikazujejo in ne spreminjajo.
