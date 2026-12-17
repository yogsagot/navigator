# Git

Pluginul git aduce git în Navigator: starea fiecărui fișier și ramura în panouri, și uneltele git ale lui PyCharm --
istoricul unui depozit cu ramurile lui, o fereastră pentru a pregăti și a face commit modificărilor, și caseta
ramurilor. Lucrează cu depozitul în care se află panoul activ și rulează singur comanda `git`, așa că are nevoie doar de
git instalat, nimic altceva.

| Comandă | Tastă | Ce deschide |
|---|---|---|
| `Utilitare > Pluginuri > Git > Istoric` | `Ctrl+Shift+G` | [Istoricul](#istoricul) |
| `Utilitare > Pluginuri > Git > Commit...` | `Alt+Shift+G` | [Fereastra Commit](#fereastra-commit) |
| `Utilitare > Pluginuri > Git > Ramuri...` | `Ctrl+Shift+B` | [Ramuri](#ramuri) |

O tastă pe care o folosește deja alt plugin sau propriile dumneavoastră atribuiri de taste rămâne liberă;
`Opțiuni > Configurare > Atribuire taste` listează tastele ferestrelor sub *Istoric Git* și *Git commit*. În afara unui
depozit comenzile sunt estompate, iar meniul spune de ce. Meniul de clic dreapta al unui fișier într-un panou (sub
*Pluginuri*) are *Git: istoricul acestui fișier*, care deschide Istoricul doar pentru acel fișier.

## Istoricul

Ramurile sunt în stânga: *Toate ramurile*, cea activă (*HEAD*), cele locale, cele la distanță grupate după depozitul la
distanță, și etichetele. `Enter` pe una dintre ele îi arată istoricul.

Commit-urile sunt în dreapta, cele mai noi primele, fiecare cu graful de commit-uri, ramurile și etichetele care indică
spre el, subiectul, autorul, data și hash-ul scurt. Ce tastați ajunge în linia *Filtru* de deasupra lor, care păstrează
commit-urile al căror subiect, autor sau hash conține fiecare cuvânt tastat. Istoricul citește atâtea commit-uri câte
spune `Opțiuni > Setări > Git` (la început 1000).

Sub commit-uri se află cel de sub cursor (hash-ul, autorul, data și mesajul întreg) și fișierele pe care le-a
modificat. `Enter` sau `F3` pe un fișier îl arată alături de versiunea sa dinaintea commit-ului.

| Tastă | Ce face |
|---|---|
| `Tab`, `Shift+Tab` | Mutare între ramuri, commit-uri și fișiere |
| `Enter` | Pe o ramură, îi arată istoricul; pe un commit, trece la fișierele lui; pe un fișier, îi arată modificările |
| `F3` | Fișierul de sub cursor alături de versiunea sa dinaintea commit-ului |
| `Ctrl+A` | Istoricul tuturor ramurilor |
| `Ctrl+R` | Recitește depozitul |
| `Esc` | Închide fereastra |

## Fereastra Commit

Modificările din arborele de lucru, sub *Conflicte*, *Pregătite*, *Modificări* și *Neurmărite*, fiecare fișier cu
litera pe care i-o dau panourile: `M` modificat, `A` adăugat, `D` șters, `R` redenumit, `?` neurmărit, `U` în
conflict. Un fișier modificat atât în ce este pregătit, cât și după aceea, apare de două ori.

| Tastă | Ce face |
|---|---|
| `Space`, `Ins` | Pregătește fișierul de sub cursor sau îl scoate din pregătire dacă este pregătit; pe titlul unui grup, întregul grup. Pregătirea unui fișier aflat în conflict îl marchează ca rezolvat |
| `Gray +`, `Gray -` | Pregătește toate modificările, scoate totul din pregătire |
| `Enter`, `F3` | Fișierul alături de cealaltă versiune a sa: un fișier pregătit alături de cel din HEAD, celelalte alături de cel pregătit |
| `F4` | Editează fișierul |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Recitește arborele de lucru |

Scrieți mesajul în linia *Mesaj* sau în întregime în editorul lui Navigator cu butonul *Mesaj*: salvați-l acolo, iar
fereastra îl preia înapoi. Bifați *Amendare* pentru a modifica ultimul commit în loc să faceți unul nou; un mesaj gol
este atunci completat cu cel al ultimului commit. *Commit* este estompat până când ceva este pregătit și există un mesaj.
*Revenire* anulează, după o întrebare, modificările fișierului de sub cursor (sau ale unui grup întreg, pe titlul lui);
fișierele pe care git nu le urmărește nu sunt atinse.

Fereastra recitește arborele de lucru ori de câte ori Navigator salvează un fișier sau termină o copiere, o mutare sau
o ștergere.

Alte pluginuri pot adăuga în meniul *Git* al ferestrei moduri de a scrie mesajul: *Sugerare mesaj (Asistent)* al
pluginului assistant scrie unul pornind de la ce este pregătit.

## Ramuri

O casetă a ramurilor: titlul ei este ramura activă, apoi urmează *Ramură nouă*, *Checkout etichetă sau revizie*,
ramurile locale și cele la distanță. Alegerea unei ramuri deschide ce se poate face cu ea:

- *Checkout* trece pe ea. O ramură la distanță este extrasă ca ramură locală nouă care o urmărește.
- *Ramură nouă din* creează o ramură care pornește de acolo și trece pe ea.
- *Îmbinare în cea curentă* o îmbină în ramura activă. Când îmbinarea se oprește la conflicte, o casetă vă spune:
  rezolvați-le, pregătiți fișierele în fereastra Commit și faceți commit.
- *Redenumire* redenumește o ramură locală.
- *Ștergere* șterge o ramură locală după o întrebare. Una ale cărei commit-uri nu se află pe nicio altă ramură este
  ștearsă doar după o a doua întrebare.

Când git refuză (de exemplu, din cauza unor modificări în arborele de lucru pe care un checkout le-ar suprascrie), este
afișat chiar mesajul lui. După fiecare schimbare, panourile și ferestrele deschise ale pluginului recitesc depozitul.

## Starea în panouri

Într-un arbore de lucru git, fiecare fișier și director listat de un panou se termină cu o literă, în culorile
intrărilor *VCS* din `Opțiuni > Culori`:

| Literă | Semnificație |
|---|---|
| `M` | Modificat |
| `A` | Adăugat (pregătit) |
| `D` | Șters |
| `R` | Redenumit sau copiat |
| `?` | Neurmărit |
| `!` | Ignorat |
| `U` | Neîmbinat: un conflict de rezolvat |

Un director primește cea mai puternică literă dintre cele ale lucrurilor modificate sub el (`U`, apoi `M`, `D`, `R`,
`A`, `?`); un fișier ignorat nu spune nimic despre directorul său. Titlul panoului numește ramura, împreună cu cât de mult
este înainte și în urma ramurii sale din amonte (`main ↑2↓1`; un HEAD detașat își arată commit-ul), iar indiciul
titlului spune același lucru în cuvinte. Ramura cedează locul înainte ca calea să fie scurtată prea mult pentru a mai
putea fi citită.

Git este citit după fiecare listare, pe firul de execuție propriu al pluginului, așa că un `git status` lent nu ține
niciodată un panou în loc. Cu *Reîmprospătare automată* activată (`Opțiuni > Manager de fișiere > Configurare`), un
`git add` sau `git commit` făcut în afara lui Navigator se vede imediat. Este citit doar discul local, niciodată o
arhivă sau o listare *Căutare:*.

## Setări

`Opțiuni > Setări > Git`:

| Setare | Ce face |
|---|---|
| *Commit-uri citite odată* | Câte commit-uri citește Istoricul |
| *Desenare graf de commit-uri* | Graful de lângă subiecte |
| *Deschidere istoric pe toate ramurile* | Istoricul începe cu istoricul tuturor ramurilor, altfel cu ramura activă |
| *Stare git* | Litera fiecărui fișier și ramura în panouri ([Starea în panouri](#starea-în-panouri)) |
