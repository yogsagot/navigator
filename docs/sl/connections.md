# Povezave

Kako se plošča postavi na strežnik in kako se shranjujejo povezave, ki jih uporabljate. Kaj je posamezna vrsta mesta
in kako je do njega mogoče priti drugače, je opisano na strani [Mesta zunaj diska](drives.md).

## Upravitelj povezav

Vsak ukaz menija *Orodja > Povezava*, na primer *SSH (SFTP)* (`Alt+F11`), odpre na levi shranjene povezave za ta
protokol, na desni pa vrstice ene povezave.

![Pogovorno okno SSH: tri shranjene povezave na levi, ime, gostitelj, prijava, vrata in mapa prve na desni](shots/link-manager.svg)

- Okno se odpre s praznimi vrsticami. Izpolnite jih in pritisnite *Poveži* za povezavo, ki ni shranjena.
- Izberite povezavo pod *Shranjeno*, da jo prenesete v vrstice. Dvojni klik se poveže z njo.
- *Novo* ustvari shranjeno povezavo z imenom, ki ga lahko prepišete. *Shrani* obdrži, kar ste spremenili; spremenjena
  povezava je označena z `*`, ob zapustitvi pa se vpraša, ali jo shraniti. *Izbriši* povezavo odstrani.
- *Poveži* pošlje aktivno ploščo tja. Iz menija *Orodja > Oddaljena lupina* namesto tega odpre lupino v oknu.

Vrstice so vrstice [povezave](#povezava). Vsaka si zapomni, kaj je vsebovala prej; `Down` v vrstici odpre njeno
zgodovino.

Upravitelj SSH ima še tri:

- *Možnosti ssh* se predajo programu `ssh`, ko se odpre oddaljena lupina.
- *Posredovanja* določajo [posredovanja vrat](#posredovanja-vrat) povezave.
- *Kopiraj ključ* postavi enega od vaših javnih ključev na strežnik, tako da poznejše povezave ne potrebujejo gesla.

*Nastavi* v upravitelju rclone zažene `rclone config` za nastavitev oddaljenih virov.

## Povezava

![Pogovorno okno SSH, izpolnjeno: gostitelj, prijava, vrata, mapa in ime ter Obdrži na seznamu povezav](shots/connect.svg)

| Vrstica | Kaj je |
|---|---|
| *Host* | Ime ali naslov strežnika. Pri SSH deluje ime `Host` iz `~/.ssh/config`, to, kar piše v datoteki, pa izpolni prazno prijavo in vrata |
| *Uporabnik* | Uporabnik, s katerim se poveže |
| *Port* | Vrata, kadar niso običajna za protokol |
| *Mapa* | Kjer se plošča na strežniku začne |
| *Ime* | Ime, pod katerim je povezava shranjena |

Vrstice se med protokoli nekoliko razlikujejo: povezava FTP ima *Šifriraj s TLS*, kar jo naredi za FTPS, mesto GVfs/KIO
pa ima samo *Ime* in *URI*.

*Obdrži na seznamu povezav* shrani povezavo pod njenim imenom, da se je mogoče znova povezati z enim korakom.

## Gesla in geslene fraze

Geslo strežnika ali geslena fraza zasebnega ključa se vpraša, kadar ga povezava potrebuje. *Shrani v zbirko ključev*
si ga zapomni v zbirki ključev namizja, tako da se ne vpraša več. Prikazano je samo tam, kjer je zbirka ključev, v
katero ga je mogoče shraniti.

## Neznan ključ gostitelja

Ko se prvič povežete s strežnikom SSH, njegovega ključa gostitelja ni v `~/.ssh/known_hosts`, zato vas vpraša, ali
naj se nadaljuje, kot to stori `ssh`.

![Vprašanje o neznanem gostitelju SSH: gostitelj, vrsta in prstni odtis njegovega ključa ter gumbi Sprejmi, Shrani in Prekliči](shots/host-key.svg)

- *Sprejmi* zaupa ključu samo za to povezavo.
- *Shrani* ga zapiše tudi v `~/.ssh/known_hosts`, tako da se ne vpraša več.
- *Prekliči* se ne poveže.

Preden sprejmete, primerjajte prikazani prstni odtis s tistim, ki ste ga dobili od skrbnika strežnika.

## Posredovanja vrat

*Posredovanja* v upravitelju SSH navajajo posredovanja vrat povezave. *Dodaj*, *Uredi* in *Izbriši* spreminjajo
seznam, ki se ob shranjevanju shrani skupaj s povezavo.

![Pogovorno okno Posredovanja vrat: dve lokalni posredovanji, eno oddaljeno in eno dinamično SOCKS, z gumbi Dodaj, Uredi in Izbriši](shots/port-forwards.svg)

| Vrsta | Kaj naredi |
|---|---|
| *Lokalno (-L)* | Vrata na tem računalniku vodijo do cilja, do katerega se pride s strežnika |
| *Oddaljeno (-R)* | Vrata na strežniku vodijo do cilja, do katerega se pride s tega računalnika |
| *Dinamično, SOCKS (-D)* | Vrata na tem računalniku so posrednik SOCKS prek strežnika |

*Naslov poslušanja* in *Vrata poslušanja* sta konec, ki čaka na povezave, *Ciljni gostitelj* in *Ciljna vrata* pa
kam se pošljejo. Dinamično posredovanje nima cilja.

## Shranjene povezave

*Orodja > Shranjene povezave* navaja shranjene povezave vseh protokolov v enem oknu. *Poveži* odpre tisto pod
kazalcem, *Uredi* jo spremeni, *Dodaj* ustvari novo, *Izbriši* pa jo odstrani. Spremembe se obdržijo, ko okno
zapustite z *OK*.

![Pogovorno okno Shranjene povezave: pet povezav prek SFTP, FTP, SMB in S3, vsaka z imenom, protokolom in strežnikom](shots/saved-links.svg)

*Orodja > Prekini povezavo*, `Alt+H`, zapre povezavo; plošča, ki jo je prikazovala, se vrne na disk.
