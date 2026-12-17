# Kontejneri i Android

Dodatak Kontejneri i Android otvara na ploči datoteke unutar pokrenutog Docker ili Podman kontejnera, ili na Android telefonu ili tabletu: pregledavajte ih, prikazujte i uređujte te kopirajte datoteke unutra i van tipkom `F5`. Ondje otvara i ljusku. Svaki korak pokreće naredbu: `docker exec`, `podman exec` ili `adb shell`, pa naredba mora biti instalirana. Stavka čija naredba nedostaje je siva, a njezin opis kaže što treba instalirati.

## Otvaranje kontejnera ili uređaja

`Alati > Veza > Docker kontejner...`, *Podman kontejner...* ili *Android uređaj (adb)...* (i pod *Veza* u popisu `Alt+F1`/`Alt+F2`) otvara upravitelj veza poput onoga za ostale protokole. Ispod vaših spremljenih veza navodi ono što je ondje sada: pokrenute kontejnere s njihovim slikama ili priključene uređaje s njihovim modelima. Odaberite jedan i pritisnite *Poveži*. `Ctrl+R` ponovno čita popis, a *Novo* zadržava odabrani kao spremljenu vezu.

| Redak | Što je |
|---|---|
| *Container* | Ime ili ID kontejnera |
| *Korisnik* | Kao koji se korisnik pokreće unutar kontejnera (`exec -u`). Prazno je vlastiti korisnik kontejnera |
| *Serijski broj* | Serijski broj uređaja, onako kako ga navodi `adb devices`. Uređaj na mreži ima i svoj port |
| *Mapa* | Gdje ploča počinje. Prazno je radna mapa kontejnera ili `/sdcard` na uređaju |

S naredbenog retka: `nav docker://web/srv`, `nav podman://box/` ili `nav adb://R58M123ABC/sdcard/DCIM`.

Uređaj mora imati uključeno USB otklanjanje pogrešaka, dopušteno za ovo računalo. Uređaj koji to još nije dopustio navodi se kao *unauthorized*; dopustite to na uređaju, zatim pokušajte ponovno.

## Što radi

Pregled, uređivanje, kopiranje unutra i van, stvaranje mapa, preimenovanje, brisanje, atributi i veze: sve radi, kao na poslužitelju. Kontejneru trebaju ljuska (`sh`) i uobičajeni alati (`ls`, `stat`, `cat`) da bi se njegove datoteke mogle čitati; kontejner izgrađen bez njih ne može se otvoriti, što Navigator i kaže. Kontejner koji se zaustavi dok je prikazan zatvara vezu, a ploča se vraća na disk.

## Ljuska ondje

`Alati > Udaljena ljuska > Docker kontejner...`, *Podman kontejner...* ili *Android uređaj (adb)...* odabire mjesto u istom upravitelju veza i ondje otvara ljusku u prozoru: `docker exec -it` s korisnikovom prijavnom ljuskom ili `adb shell`, u odabranoj mapi. Prozor se zatvara kad ljuska završi, a ostaje otvoren kad sama naredba nije uspjela, kako biste mogli pročitati zašto.
