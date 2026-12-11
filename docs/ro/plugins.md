# Pluginuri

Un plugin este cod scris de altcineva decât autorii lui Navigator, pe care Navigator îl încarcă la pornire. Un
plugin poate adăuga comenzi, elemente de meniu, ferestre, setări, coloane de panou, conexiuni și formate de arhivă,
sau poate refuza o operație (un plugin poate, de exemplu, să împiedice ștergerea anumitor fișiere). Pluginurile nu
fac parte din DOS Navigator, care nu avea niciunul.

**Un plugin rulează cu drepturile dumneavoastră**: poate citi și modifica tot ce puteți și dumneavoastră. Instalați
pluginuri din catalog, ale cărui pluginuri le-a citit cineva, sau de la oameni în care aveți încredere.

Orice modificare a pluginurilor intră în vigoare la următoarea pornire a lui Navigator. Navigator nu încarcă și nu
descarcă niciodată un plugin cât timp rulează.

## Unde adaugă pluginurile în meniuri

Pluginurile nu lungesc meniurile lui Navigator. Un joc se află în `≡ > Jocuri`, care ia locul lui *Joc* odată ce
este instalat un plugin de joc, cu jocul propriu al lui Navigator primul. Ce adaugă un plugin într-un alt meniu se
află în submeniul *Pluginuri* al acelui meniu (`Utilitare > Pluginuri`, `Disc > Pluginuri`), la fel cum ce adaugă
într-un meniu de clic dreapta se află în submeniul *Pluginuri* al acelui meniu. Fiecare apare doar când un plugin a
pus ceva în el.

O funcție care făcea parte din Navigator înainte să devină unul dintre [pluginurile proprii ale lui
Navigator](#pluginurile-proprii-ale-lui-navigator) își păstrează vechiul loc: *Fișier > Proiecte*, *Fișier >
Codificare > Criptare*, *Editare > Opțiuni > Previzualizare alăturată*, *Editare > Server de limbaj*, *Disc > Mărimi directoare* și intrările din *Utilitare > Legătură* și *Utilitare > Shell la
distanță*.

## Pluginurile proprii ale lui Navigator

Și aceste pluginuri sunt scrise de autorii lui Navigator, dar nu fac parte din pachetele lui Navigator: instalați
unul din [catalog](#catalogul) sau cu `nav plugin install ID`. După instalare, manualul său apare sub *Pluginuri* la
sfârșitul cuprinsului Ajutorului.

| Plugin | Ce adaugă |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Servere FTP și FTPS, partajări Windows și Samba, Amazon S3 și stocări compatibile, și orice depozit la distanță pe care îl are rclone |
| `containers`, `k8s` | Containere Docker și Podman, dispozitive Android prin adb, poduri Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument și altele, afișate ca pagină de `F3` |
| `encryption` | *Fișier > Codificare > Criptare*, cu GnuPG sau age |
| `dirsizes` | *Disc > Mărimi directoare*: ce ocupă spațiul dintr-un director |
| `preview` | *Editare > Opțiuni > Previzualizare alăturată*: Afișarea unui text Markdown sau HTML randat alături de el |
| `lsp` | *Editare > Server de limbaj*: Deschide textul pe serverul de limbaj pe care lsp.ini îl numește pentru el |
| `api` | *Utilitare > Pluginuri > Client API*: Cereri HTTP trimise și păstrate cum le păstrează Bruno, cu medii și istoric; Postman, OpenAPI și cURL importate |
| `irc` | *Utilitare > Pluginuri > Client IRC*: IRC vorbit cum îl vorbește mIRC, o filă pentru fiecare canal și discuție privată, cu jurnale și transferuri de fișiere DCC |
| `projects` | *Fișier > Proiecte*: arborele unui dosar lângă editor, fișierele sale în file |
| `processes`, `services` | Lista de procese și monitorul de sistem; serviciile sistemului |
| `git`, `vcs` | Istoricul, commit-urile și ramurile git; litere de stare pentru git, Mercurial, Subversion și Jujutsu |

Catalogul le cuprinde pe celelalte: copii de rezervă, instantanee, seifuri, etichete, fotografii, muzică, unelte
PDF, un player de muzică, sarcini cron, o partajare web, un asistent și jocuri.

## Caseta Pluginuri

`Opțiuni > Pluginuri` listează fiecare plugin, cu versiunea și starea lui:

| Stare | Ce înseamnă |
|---|---|
| Rulează | Încărcat și funcționează |
| Oprit | Dezactivat; Navigator nu îl încarcă |
| Eșuat | A dat o eroare la încărcare sau la pornire și a fost lăsat deoparte. Rândurile de sub listă spun întâi de ce; [`De ce`](#când-un-plugin-eșuează) arată tot raportul |
| Pentru alt Navigator | A fost scris pentru o altă versiune a lui Navigator sau a interfeței sale pentru pluginuri și nu este încărcat |
| Pornit la repornire, Oprit la repornire, Eliminat la repornire, *versiune* la repornire | O modificare care așteaptă ca Navigator să pornească din nou |

Rândurile de sub listă sunt despre pluginul de sub cursor: de ce a eșuat sau a fost lăsat deoparte, dacă s-a
întâmplat asta, apoi descrierea lui, categoria și etichetele, apoi de unde provine: instalat de Navigator, instalat
cu pip sau un director din `plugins/` de lângă `navigator.ini`.

| Buton | Ce face |
|---|---|
| Activare, Dezactivare | Pornește sau oprește pluginul de la următoarea pornire. Se scrie în `navigator.ini`, sub `[plugins]` |
| Eliminare | Elimină un plugin instalat de Navigator și întreabă dacă să elimine și setările lui, tabelele lui din baza de date și fișierele lui. Un plugin instalat cu pip se elimină cu pip; unul din `plugins/` prin ștergerea directorului său |
| Instalare | Instalează un plugin dintr-un fișier sau de la o adresă (vezi mai jos) |
| Catalog | Deschide [catalogul](#catalogul) |
| Setări | Deschide pagina pluginului din `Opțiuni > Setări`, pentru un plugin care rulează și are una |
| De ce | Pentru un plugin care a eșuat sau a fost lăsat deoparte: [de ce](#când-un-plugin-eșuează), în întregime |
| Repornire | Pornește Navigator din nou, păstrând ferestrele de pe desktop, ca modificările să intre în vigoare. Întreabă despre textele nesalvate și lucrul în fundal la fel ca la ieșire |
| Închide | Închide caseta. Ce au făcut butoanele se păstrează |

## Când un plugin eșuează

`De ce` deschide o casetă cu motivul pentru care pluginul a eșuat și, sub el, raportul pe care Navigator l-a scris
în `errors.log` (lângă baza sa de date) când pluginul a dat o eroare în timp ce era importat, înregistrat sau
pornit: eroarea și rândurile de cod din care a venit, ultimul rând fiind eroarea însăși. `Copiază` pune motivul și
raportul în clipboard, pentru a le trimite celui care întreține pluginul. Un plugin lăsat deoparte înainte să ruleze
vreun cod al său (fișierul său `plugin.toml` nu a putut fi citit sau este pentru alt Navigator) nu are raport:
motivul este tot ce există.

Motive frecvente:

| Motiv | Ce e de făcut |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Pluginul are nevoie de o bibliotecă ce nu este instalată. Reinstalați-l din catalog, care instalează ce îi trebuie, sau instalați biblioteca |
| `... is not an installed package` | Un punct de intrare numește un pachet pe care Python nu îl găsește: un plugin eliminat cu pip, dar nu complet. Reinstalați-l sau eliminați-l cu pip |
| `... has the id` | Două pluginuri au același id; se încarcă primul găsit, iar celălalt este lăsat deoparte |

## Catalogul

`Catalog` citește indexul de pluginuri, lista pluginurilor pe care le-au citit cei care întrețin Navigator, și le
arată într-un tabel atât de mare cât permite ecranul. Tastați în `Căutare` (sau tastați direct în tabel) ca să
rămână pluginurile care au fiecare cuvânt tastat în nume, descriere sau etichete. `Categorie` le păstrează pe cele
de un singur fel: fișiere și unități, vizualizatoare și documente, dezvoltare, sistem, multimedia, productivitate,
IA, jocuri, sau pe toate. Fiecare rând arată:

| Coloană | Ce arată |
|---|---|
| Stare | *Instalat*, *Actualizare* (a apărut o versiune mai nouă decât a dumneavoastră), *Indisponibil* (nicio versiune nu se potrivește cu acest Navigator, Python sau calculator), sau nimic: neinstalat |
| Modul, Nume | Id-ul pluginului și numele lui |
| Categorie | Ce fel de plugin este (pe un ecran destul de lat; altfel este arătată sub tabel) |
| Cea mai nouă | Cea mai nouă versiune a lui care se potrivește cu acest Navigator, Python și calculator |
| Instalat | Versiunea pe care o aveți, dacă o aveți |
| Descriere | Ce face (pe un ecran destul de lat; altfel este arătată sub tabel) |

Pluginurile instalate sunt desenate în culoarea de evidențiere a listei, actualizările îngroșat, iar cele
indisponibile estompat. Clic pe titlul unei coloane sortează după ea, iar încă un clic inversează ordinea. Rândul de
deasupra tabelului numără pluginurile listate, câte sunt instalate și câte au o actualizare. Sub tabel se află
descrierea pluginului de la cursor, categoria și etichetele lui, și ce este instalat din el.

Butonul de lângă spune ce va face: `Instalare` instalează cea mai nouă versiune potrivită, `Actualizare` înlocuiește
versiunea dumneavoastră cu ea, iar pe el scrie `Instalat` (și nu face nimic) când o aveți pe cea mai nouă. Dublu
clic pe un rând, sau Enter pe el, face același lucru. Catalogul rămâne deschis, iar rândul lui devine *Instalat*,
așa că puteți trece la următorul plugin. `Actualizează tot`, sus, actualizează fiecare plugin care are o
actualizare, unul după altul, sub o bară de progres; `Anulare` se oprește după ce se termină pluginul care se
instalează, iar un plugin care eșuează este menționat la sfârșit, în timp ce restul se actualizează în continuare.
Ce este instalat rulează de la următoarea pornire a lui Navigator: închiderea catalogului revine la caseta
Pluginuri, unde `Repornire` face asta.

Fiecare plugin și fiecare bibliotecă de care are nevoie este descărcată și verificată după suma de control pe care
o dă indexul; un fișier care diferă este refuzat. Indexul este semnat, iar Navigator verifică semnătura când este
instalat `gpg`. Când rândul de jos al catalogului spune că indexul nu este verificat, Navigator nu l-a putut
verifica și se bazează pe conexiunea securizată și pe sumele de control.

## Instalarea dintr-un fișier

`Instalare` cere wheel-ul unui plugin (un fișier `.whl`), un `.zip` al pachetului său sau o adresă `https://` a
oricăruia dintre ele. Nimeni nu a verificat un plugin instalat astfel, așa că Navigator întreabă înainte de a-l
instala.

## Din linia de comandă

Comanda `nav plugin` face același lucru fără a deschide Navigator:

```
nav plugin list                    fiecare plugin și starea lui
nav plugin search WORDS            pluginurile din catalog cu acele cuvinte (--category ID: de un fel)
nav plugin install NAME            un plugin din catalog (NAME==VERSION pentru o versiune anume)
nav plugin install FILE.whl        un plugin dintr-un fișier sau de la o adresă https://, după întrebare
nav plugin update                  versiuni mai noi ale celor instalate din catalog
nav plugin disable NAME            și enable
nav plugin remove NAME             --purge elimină și setările, tabelele și fișierele lui
nav plugin info NAME               ce spune pluginul despre sine și unde se află
```

`nav --no-plugins` pornește Navigator fără niciun plugin, ceea ce ajută când un plugin împiedică Navigator să
funcționeze.

## Unde sunt păstrate pluginurile

Navigator păstrează pluginurile pe care le instalează în `~/.local/share/navigator/plugins/` (sub `$XDG_DATA_HOME`
când aceasta este setată), iar fișierele proprii ale unui plugin în `~/.local/share/navigator/plugin-data/`.
Navigator nu încarcă niciun plugin dintr-un director pe care îl poate modifica alt utilizator. Paginile de ajutor ale
unui plugin sunt listate pe pagina de cuprins a acestui ajutor, sub *Pluginuri*.
