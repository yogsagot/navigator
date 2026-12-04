# Copiere și lipire în Navigator

Copierea și lipirea într-un program de terminal sunt mai puțin simple decât par. Navigator nu are o fereastră proprie,
așa că nu poate comunica direct cu clipboardul desktopului, cum face un editor grafic. Are două căi de a ajunge la el:

- **Un mic utilitar de clipboard** instalat pe calculator (`xclip` sau `xsel` pe X11, `wl-clipboard` pe Wayland).
  Navigator îi dă textul utilitarului, iar acesta îl pune în clipboard. Aceasta este calea sigură.
- **Terminalul dumneavoastră.** Navigator poate cere terminalului să pună text în clipboard sau să-l citească înapoi.
  Unele terminale fac acest lucru, altele vă întreabă mai întâi, iar altele ignoră cu totul cererea.

Pe deasupra, terminalele păstrează unele taste pentru ele însele, așa că o tastă care copiază într-un terminal s-ar
putea să nu ajungă niciodată la Navigator în altul. Acest ghid explică ce funcționează și unde, și cum să configurați
lucrurile astfel încât totul să meargă de la sine.

## Pornire rapidă

1. **Instalați un utilitar de clipboard.** Aflați ce fel de sesiune de desktop rulați:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Apoi instalați utilitarul potrivit:

   | Sesiune   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` funcționează la fel de bine ca `xclip`; aveți nevoie doar de unul dintre ele.

2. **În editor, folosiți Ctrl+C, Ctrl+X și Ctrl+V.** Funcționează în toate terminalele încercate până acum.

3. **Dacă folosiți Ghostty**, adăugați aceste linii în `~/.config/ghostty/config` (sau `config.ghostty`) și reporniți
   Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Atât le trebuie celor mai mulți. Restul ghidului este detaliul din spatele acestor pași. Rulați Navigator pe un server
prin ssh? Vedeți [Pe un server la distanță prin ssh](#pe-un-server-la-distanță-prin-ssh).

## Taste

Tastele depind de locul în care vă aflați în Navigator.

### În editor (F4)

| Pentru a                                   | Apăsați                             |
|--------------------------------------------|-------------------------------------|
| Copia                                      | **Ctrl+C**, Ctrl+Ins sau Ctrl+Alt+C |
| Tăia                                       | **Ctrl+X**, Shift+Del sau Ctrl+Alt+X |
| Lipi                                       | **Ctrl+V**, Shift+Ins sau Ctrl+Alt+V |
| Șterge blocul marcat fără a-l copia        | Ctrl+Del                            |

Toate patru se află și în partea de sus a meniului **Editare** (pe bara de meniu cât timp un editor este activ).

Copierea și tăierea lucrează asupra blocului marcat. Pentru a marca un bloc, țineți apăsat Shift în timp ce mutați
cursorul sau trageți cu mouse-ul.

Există trei seturi de taste pentru că niciun set nu funcționează peste tot:

- **Ctrl+Ins / Shift+Del / Shift+Ins** sunt tastele originale din DOS Navigator. Unele terminale păstrează Ctrl+Ins și
  Shift+Ins pentru ele (vedeți [Note despre terminale](#note-despre-terminale)).
- **Ctrl+C / Ctrl+X / Ctrl+V** sunt tastele pe care le folosesc toate celelalte programe.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** sunt un set de rezervă, pentru cazul în care terminalul sau desktopul le
  ocupă pe celelalte două.

> **Veniți din DOS Navigator?** Editorul său folosea Ctrl+C, Ctrl+X și Ctrl+V pentru pagina în jos, cursorul în jos
> și comutarea inserare/suprascriere (tastele WordStar). Navigator le folosește în schimb pentru clipboard. PgDn,
> Down și Ins fac în continuare aceste lucruri. Nici celelalte taste WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S și
> așa mai departe) nu sunt atribuite implicit; încărcați `keybindings_wordstar.ini` din *Opțiuni > Configurare >
> Atribuire taste > Încărcare* pentru a le recupera, sau `keybindings_dn151.ini` pentru a avea și Ctrl+C/X/V ale lui
> DN.

### În liniile de introducere din casete de dialog și în linia de comandă

| Pentru a | Apăsați                                                                                              |
|----------|------------------------------------------------------------------------------------------------------|
| Copia    | Ctrl+Ins: copiază selecția sau toată linia dacă nu este nimic selectat. Ctrl+C copiază o selecție.   |
| Tăia     | Shift+Del                                                                                            |
| Lipi     | Shift+Ins sau Ctrl+V                                                                                 |

Pentru a selecta text într-o linie, țineți apăsat Shift și mutați cursorul, sau trageți cu mouse-ul.

În linia de comandă de sub panouri, **Ctrl+E și Ctrl+X merg înapoi și înainte prin istoricul comenzilor**, așa că
acolo Ctrl+X nu taie.

### În consolă (Ctrl+O)

Selectați text trăgând cu mouse-ul sau faceți dublu clic pe un cuvânt. Apoi:

| Pentru a | Apăsați                                                                              |
|----------|--------------------------------------------------------------------------------------|
| Copia    | Ctrl+Ins, sau Ctrl+C când nu rulează niciun program                                  |
| Lipi     | Tasta de lipire proprie a terminalului (de obicei Ctrl+Shift+V) sau un clic de mijloc |

Când în consolă rulează un program, Ctrl+C merge la acel program (de obicei pentru a-l opri), cum v-ați aștepta.
Textul pe care îl lipiți merge tot la programul care rulează.

### Alte moduri de a copia

- **Calculator**: butonul *Copiază* (*Clasic*) și *Calculator > Copiază* (în orice variantă) pun rezultatul în
  clipboard.
- **Captură de ecran** (Alt+Shift+Ins): mutați și dimensionați zona cu săgețile și Shift+săgeți, apoi apăsați Enter
  pentru a copia acea parte a ecranului ca text -- sau trageți zona cu mouse-ul, iar ea este copiată când eliberați
  butonul. Esc sau un clic dreapta ies fără a copia.
- **Suma pe coloană** (Alt+Ins în editor, cu blocurile verticale activate): adună numerele din coloana marcată și pune
  totalul în clipboard.

## Mouse-ul și selecția primară

Pe Linux există de fapt două clipboarduri:

- **clipboardul**, umplut de Copiere și citit de Lipire;
- **selecția primară**, umplută doar prin selectarea textului și lipită cu butonul din mijloc al mouse-ului.

Navigator urmează aceeași convenție. Când trageți peste text în editor, în consolă sau într-o linie de introducere,
acesta devine selecția primară, iar un **clic de mijloc** lipește selecția primară. Un **dublu clic** selectează un
cuvânt.

Deoarece Navigator folosește el însuși mouse-ul, selecția cu mouse-ul a terminalului nu este disponibilă cât timp
rulează Navigator. Pentru a o folosi totuși (pentru a selecta text în felul terminalului sau pentru a ajunge la
meniul său de clic dreapta), **țineți apăsat Shift** în timp ce trageți sau faceți clic. Acest lucru funcționează în
majoritatea terminalelor.

## Lipirea proprie a terminalului

Terminalul are propria tastă de lipire, de obicei **Ctrl+Shift+V**, și un element Paste în meniul său. Această lipire
o face terminalul: tastează conținutul clipboardului desktopului în Navigator ca și cum l-ați fi tastat dumneavoastră.
Funcționează indiferent de setările lui Navigator și indiferent dacă este instalat sau nu un utilitar de clipboard.

De aceea lipirea unui text copiat în alt program poate funcționa foarte bine, în timp ce copierea *din* Navigator nu
funcționează: prima direcție este treaba terminalului, a doua este a lui Navigator.

## Setarea „Clipboardul sistemului”

**Opțiuni > Configurare > Configurare sistem > Clipboardul sistemului**

- **Activată** (implicit): Copierea pune textul în clipboardul desktopului, astfel încât alte programe îl pot lipi,
  iar Lipirea citește clipboardul desktopului.
- **Dezactivată**: Navigator își păstrează un clipboard privat, cum făcea DOS Navigator. Nimic din ce copiați nu
  iese din Navigator. Lipirea proprie a terminalului (Ctrl+Shift+V) aduce în continuare ce conține clipboardul
  desktopului.

Navigator păstrează întotdeauna propria copie a ultimului lucru copiat, oricum ar fi setată această opțiune.

## Note despre terminale

Unele terminale păstrează anumite taste pentru ele înainte ca Navigator să le vadă vreodată și diferă în privința
permisiunii pe care o dau unui program de a folosi clipboardul.

| Terminal                                  | Păstrează pentru sine                         | Îi permite lui Navigator să folosească clipboardul | Ce trebuie făcut                         |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Copiere: da. Lipire: vă întreabă mai întâi | Dezactivați tastele (mai jos)            |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (nu se poate schimba)     | Nu                               | Instalați un utilitar de clipboard; folosiți Ctrl+C/X/V |
| **PyCharm și alte terminale JetBrains**   | –                                             | Nu                               | Instalați un utilitar de clipboard       |

### Ghostty

Implicit, Ghostty folosește **Ctrl+Ins** pentru a copia propria selecție și **Shift+Ins** pentru a lipi selecția
primară, așa că aceste taste nu ajung niciodată la Navigator. Mai folosește Shift+PgUp, Shift+PgDn, Shift+Home și
Shift+End pentru derulare, de care editorul are nevoie pentru marcarea textului. Adăugați acestea în fișierul de
configurare al lui Ghostty și reporniți Ghostty (închideți toate ferestrele; o filă nouă nu este suficientă):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Puteți copia și lipi în continuare în Ghostty însuși cu Ctrl+Shift+C și Ctrl+Shift+V.

Ghostty cere permisiunea înainte ca un program să poată *citi* clipboardul. Dacă nu aveți instalat niciun utilitar de
clipboard, Navigator nu vă așteaptă răspunsul și lipește în schimb propria ultimă copie. Pentru a-i permite lui
Navigator să citească clipboardul fără să întrebe, adăugați:

```
clipboard-read = allow
```

Pentru a vedea ce taste atribuie Ghostty, rulați `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Aceste terminale sunt toate construite pe aceeași bibliotecă (VTE), care tratează ea însăși **Ctrl+Ins** (copiere) și
**Shift+Ins** (lipirea selecției primare). Nu există nicio setare care să elibereze aceste taste, așa că folosiți în
schimb **Ctrl+C / Ctrl+X / Ctrl+V** (sau Ctrl+Alt+C / X / V).

Ele ignoră și cererile unui program de a folosi clipboardul, așa că **un utilitar de clipboard este obligatoriu**
pentru a copia din Navigator.

În **xfce4-terminal**, deschideți și *Edit > Preferences > Advanced* și activați **Disable all menu access keys** și
**Disable menu shortcut key**. Altfel terminalul își deschide propriile meniuri la Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H și F10, pe care le folosește Navigator. Aceasta nu are legătură cu clipboardul, dar este următorul lucru de
care v-ați lovi.

### PyCharm și alte IDE-uri JetBrains

Terminalul încorporat ignoră cererile unui program de a folosi clipboardul, așa că instalați un utilitar de
clipboard. Cu opțiunea *Clipboardul sistemului* dezactivată, copierea și lipirea în interiorul lui Navigator
funcționează și fără el.

## Fără un utilitar de clipboard

Navigator funcționează și fără un utilitar de clipboard instalat:

- Copierea și lipirea **în interiorul lui Navigator** funcționează. Când clipboardul desktopului nu poate fi citit,
  Navigator lipește propria ultimă copie. Prima dată când se întâmplă acest lucru, un mesaj sugerează instalarea unui
  utilitar de clipboard.
- Copierea **din Navigator** în alte programe funcționează doar dacă terminalul acceptă cererea (Ghostty o acceptă;
  xfce4-terminal, GNOME Terminal și PyCharm nu).
- Lipirea **în Navigator** din alte programe funcționează întotdeauna cu tasta de lipire proprie a terminalului
  (Ctrl+Shift+V).

Problema este că Lipirea din Navigator poate lipi atunci ce *ați copiat ultima dată în Navigator*, nu ce ați copiat
între timp în alt program.

## Pe un server la distanță prin ssh

Când rulați Navigator pe altă mașină prin ssh, Navigator rulează *acolo*, dar clipboardul pe care îl doriți este pe
calculatorul *dumneavoastră*. Un utilitar de clipboard pe server nu poate ajuta singur: serverul nu are desktop, așa
că `xclip` de acolo nu are unde să pună textul. Există trei moduri de a acoperi această distanță și puteți folosi mai
multe dintre ele.

**Copierea și lipirea în interiorul lui Navigator funcționează întotdeauna**, orice ați configura. Când clipboardul de
pe calculatorul dumneavoastră nu poate fi accesat, Navigator lipește propria ultimă copie.

### Lipirea înăuntru: tasta de lipire a terminalului

Lipirea proprie a terminalului (de obicei **Ctrl+Shift+V**, sau meniul său) tastează clipboardul local în sesiunea
ssh. Nu are nevoie de nicio configurare și este cea mai rapidă cale de a aduce text de pe calculatorul
dumneavoastră, deoarece nimic nu trebuie să călătorească înapoi pentru a-l aduce. Tastele de lipire ale lui Navigator
sunt necesare doar pentru textul copiat în interiorul lui Navigator.

### Copierea în afară: terminalul (OSC 52)

Navigator îi cere terminalului local să pună textul copiat în clipboard, folosind o funcție a terminalului numită
OSC 52. Cererea circulă prin conexiunea ssh ca orice altă ieșire, așa că nu are nevoie de nimic pe server. Dacă
funcționează depinde de terminalul **local**:

| Terminal                                  | Copiere în afară                                 |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Funcționează                                     |
| kitty                                     | Funcționează (`clipboard_control` trebuie să permită `write-clipboard`, cum face implicit) |
| Alacritty                                 | Funcționează (`osc52` din `[terminal]` nu trebuie să fie `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Nu este acceptat; folosiți redirecționarea X11 (mai jos) |
| PyCharm și alte terminale JetBrains       | Nu este acceptat                                 |

Pentru a vă testa terminalul fără Navigator, rulați aceasta pe server și apoi lipiți pe calculatorul dumneavoastră:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Dacă sosește `hello`, atunci funcționează și copierea din Navigator. Dacă nu, terminalul ignoră OSC 52.

OSC 52 poate și *citi* clipboardul, dar majoritatea terminalelor refuză sau vă întreabă mai întâi, așa că pentru a
lipi înăuntru folosiți tasta de lipire a terminalului.

### În ambele sensuri: redirecționarea X11

ssh poate transporta conexiunile X11 de la server înapoi la calculatorul dumneavoastră. Serverul primește atunci un
`DISPLAY` care duce la desktopul dumneavoastră, iar utilitarul de clipboard al lui Navigator de pe server ajunge la
clipboardul **dumneavoastră**, pentru copiere și pentru lipire, indiferent ce acceptă terminalul.

Aveți nevoie de:

- **Pe calculatorul dumneavoastră**: un server X. Orice desktop X11 are unul; pe Wayland, XWayland face această treabă
  și împarte clipboardul cu programele Wayland.
- **Pe server**: `xclip` (sau `xsel`) și `xauth` (`sudo apt install xclip xauth`, sau `sudo dnf install xclip
  xorg-x11-xauth`), și `X11Forwarding yes` în `/etc/ssh/sshd_config`, pe care majoritatea distribuțiilor îl setează
  deja. Verificați cu `sudo sshd -T | grep -i x11forwarding`.

Apoi conectați-vă cu **`-Y`**:

```sh
ssh -Y user@server
```

Prima dată s-ar putea să vedeți `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Este inofensiv: `xauth`
creează fișierul, iar mesajul nu mai apare. Pentru a verifica dacă funcționează:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Porniți Navigator din aceeași sesiune, cu opțiunea *Clipboardul sistemului* activată. Pentru a redirecționa X11 la
fiecare conectare la acel server, adăugați aceasta în `~/.ssh/config` pe calculatorul dumneavoastră:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

De reținut:

- **Securitate.** `-Y` îi încredințează serverului sesiunea X: un program de pe el, sau oricine are root acolo, vă
  poate citi tastele apăsate, ecranul și clipboardul cât timp sunteți conectat. Folosiți-l doar cu servere în care
  aveți încredere. Simplul `-X` restricționează serverul, dar restricția poate împiedica și `xclip` să vă citească
  clipboardul, așa că lipirea s-ar putea să nu funcționeze.
- **Lipirea are o mică întârziere.** Fiecare lipire din Navigator pornește `xclip` pe server, care vă aduce
  clipboardul prin rețea. Câteva sute de milisecunde sunt normale prin internet. Tasta de lipire a terminalului evită
  acest drum dus-întors. Dacă aducerea durează mai mult de 2 secunde, Navigator renunță și lipește propria ultimă
  copie.
- **O copie poate dispărea la deconectare.** `xclip` continuă să servească textul copiat de pe server, așa că lipiți-l
  undeva pe calculatorul dumneavoastră înainte de a vă deconecta, dacă aveți nevoie de el după aceea.

### În tmux sau screen

În **tmux**, lăsați tmux să transmită cererile de copiere OSC 52 către terminal adăugând aceasta în `~/.tmux.conf`:

```
set -g set-clipboard on
```

Redirecționarea X11 funcționează în tmux atâta timp cât sesiunea tmux a fost pornită dintr-o sesiune ssh cu
redirecționare. O sesiune creată mai devreme, sau reatașată dintr-o conexiune nouă, păstrează vechiul `DISPLAY`.
Rulați acolo `export DISPLAY=...` cu noua valoare, sau porniți Navigator într-o fereastră tmux nouă.

Dacă un terminal afișează caractere fără sens când copiați, puteți dezactiva calea prin terminal pornind Navigator cu
`NAVKIT_CLIPBOARD=off nav`.

## Depanare

**Copierea nu face nimic, sau textul nu ajunge în alte programe.**
Nu este instalat niciun utilitar de clipboard, iar terminalul ignoră cererea lui Navigator. Instalați `xclip` sau
`wl-clipboard` (vedeți [Pornire rapidă](#pornire-rapidă)).

**Lipirea lipește un text vechi, nu ce tocmai am copiat în alt program.**
Navigator nu a putut citi clipboardul desktopului și a folosit propria ultimă copie. Instalați un utilitar de
clipboard. În Ghostty puteți seta și `clipboard-read = allow`. Până atunci, folosiți tasta de lipire a terminalului
(Ctrl+Shift+V).

**Shift+Ins lipește altceva decât Ctrl+V.**
Terminalul a prins Shift+Ins și a lipit *selecția primară* (ultimul text evidențiat oriunde) în loc de clipboard. În
Ghostty, dezactivați tasta cum este arătat mai sus. În xfce4-terminal și GNOME Terminal, folosiți Ctrl+V.

**O tastă nu face absolut nimic.**
Probabil terminalul sau desktopul păstrează acea tastă. Dintr-o copie a surselor lui Navigator puteți vedea ce sosește
de fapt:

```sh
./venv/bin/python tools/keyprobe.py
```

Apăsați tasta. Dacă nu se afișează nimic, terminalul a păstrat-o. Apăsați `q` de două ori pentru a ieși. Folosiți o
altă tastă dintre cele enumerate mai sus, sau atribuiți-o pe a dumneavoastră (secțiunea următoare).

**Prin ssh, textul copiat nu ajunge niciodată pe calculatorul meu.**
Serverul nu are desktop, iar terminalul local ignoră OSC 52. Folosiți redirecționarea X11 (`ssh -Y`) sau un terminal
care acceptă OSC 52; vedeți [Pe un server la distanță prin ssh](#pe-un-server-la-distanță-prin-ssh).

**Prin ssh, lipirea durează puțin.**
Cu redirecționarea X11, fiecare lipire vă aduce clipboardul prin rețea. Folosiți tasta de lipire a terminalului
(Ctrl+Shift+V) pentru text de pe calculatorul dumneavoastră; nu are nevoie de drumul dus-întors.

**Funcționează într-un terminal și în altul nu.**
Este de așteptat. Verificați acel terminal în [Note despre terminale](#note-despre-terminale).

## Schimbarea tastelor

Fiecare tastă poate fi schimbată în **Opțiuni > Configurare > Atribuire taste**, sau în
`~/.config/navigator/keybindings.ini`. O comandă poate avea mai multe taste, separate prin virgule:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

O tastă poate aparține unei singure comenzi în același loc. Pentru a da Ctrl+C altei funcții în editor, luați-o mai
întâi de la `clipboard_copy`.

Navigator scrie fișierul cu toate valorile implicite la prima pornire și păstrează ce este scris acolo. Dacă fișierul
dumneavoastră este mai vechi decât o schimbare a valorilor implicite, își păstrează tastele vechi. Alegeți comanda în
caseta de dialog *Atribuire taste* și apăsați **Implicit** pentru a le lua pe cele noi.
