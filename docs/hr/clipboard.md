# Kopiranje i lijepljenje u Navigatoru

Kopiranje i lijepljenje unutar terminalskog programa nije tako jednostavno kako izgleda. Navigator nema vlastiti
prozor, pa ne može izravno razgovarati s međuspremnikom vaše radne površine kao što to može grafički uređivač.
Do njega dolazi na dva načina:

- **Mali alat za međuspremnik** instaliran na vašem računalu (`xclip` ili `xsel` na X11, `wl-clipboard` na
  Waylandu). Navigator preda tekst alatu, a alat ga stavi u međuspremnik. To je pouzdan način.
- **Vaš terminal.** Navigator može zatražiti od terminala da stavi tekst u međuspremnik ili da ga pročita. Neki
  terminali to rade, neki prije toga pitaju vas, a neki zahtjev posve zanemare.

Povrh toga, terminali neke tipke zadržavaju za sebe, pa tipka koja u jednom terminalu kopira u drugom možda nikad
ne dođe do Navigatora. Ovaj vodič objašnjava što radi gdje i kako sve podesiti da jednostavno sve radi.

## Brzi početak

1. **Instalirajte alat za međuspremnik.** Doznajte kakvu sesiju radne površine koristite:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Zatim instalirajte alat za nju:

   | Sesija    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` radi jednako dobro kao `xclip`; treba vam samo jedan od njih.

2. **U uređivaču koristite Ctrl+C, Ctrl+X i Ctrl+V.** Rade u svakom dosad isprobanom terminalu.

3. **Ako koristite Ghostty**, dodajte ove retke u `~/.config/ghostty/config` (ili `config.ghostty`) i ponovno
   pokrenite Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

To je sve što većini ljudi treba. Ostatak ovog vodiča su pojedinosti iza toga. Pokrećete li Navigator na
poslužitelju preko ssh-a? Pogledajte [Na udaljenom poslužitelju preko ssh-a](#na-udaljenom-poslužitelju-preko-ssh-a).

## Tipke

Tipke ovise o tome gdje se u Navigatoru nalazite.

### U uređivaču (F4)

| Za                                         | Pritisnite                          |
|--------------------------------------------|-------------------------------------|
| Kopiranje                                  | **Ctrl+C**, Ctrl+Ins ili Ctrl+Alt+C |
| Izrezivanje                                | **Ctrl+X**, Shift+Del ili Ctrl+Alt+X |
| Lijepljenje                                | **Ctrl+V**, Shift+Ins ili Ctrl+Alt+V |
| Brisanje označenog bloka bez kopiranja     | Ctrl+Del                            |

Sve četiri su i na vrhu izbornika **Editor** (na traci izbornika dok je uređivač aktivan).

Kopiranje i izrezivanje djeluju na označeni blok. Za označavanje bloka držite Shift dok pomičete pokazivač ili
povlačite mišem.

Postoje tri skupa tipki jer nijedan skup ne radi svugdje:

- **Ctrl+Ins / Shift+Del / Shift+Ins** su izvorne tipke DOS Navigatora. Neki terminali Ctrl+Ins i Shift+Ins
  zadržavaju za sebe (vidi [Napomene o terminalima](#napomene-o-terminalima)).
- **Ctrl+C / Ctrl+X / Ctrl+V** su tipke koje koristi svaki drugi program.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** su pričuvni skup, za slučaj da vaš terminal ili radna površina uzme
  druga dva.

> **Dolazite iz DOS Navigatora?** Njegov je uređivač koristio Ctrl+C, Ctrl+X i Ctrl+V za Page Down, pomak
> pokazivača prema dolje i prebacivanje umetanja/pisanja preko (WordStar tipke). Navigator ih umjesto toga koristi
> za međuspremnik. PgDn, Down i Ins i dalje rade te poslove. Ni ostale WordStar tipke (Ctrl+K..., Ctrl+Q...,
> Ctrl+E, Ctrl+S i tako dalje) nisu zadano povezane; učitajte `keybindings_wordstar.ini` iz Mogućnosti >
> Konfiguracija > Prečaci tipkovnice > Učitaj da biste ih vratili, ili `keybindings_dn151.ini` da biste dobili i
> DN-ove Ctrl+C/X/V.

### U recima za unos dijaloških okvira i u naredbenom retku

| Za          | Pritisnite                                                                                            |
|-------------|-------------------------------------------------------------------------------------------------------|
| Kopiranje   | Ctrl+Ins: kopira odabir ili cijeli redak ako ništa nije odabrano. Ctrl+C kopira odabir.               |
| Izrezivanje | Shift+Del                                                                                             |
| Lijepljenje | Shift+Ins ili Ctrl+V                                                                                  |

Za odabir teksta u retku držite Shift i pomičite pokazivač ili povlačite mišem.

U naredbenom retku ispod ploča **Ctrl+E i Ctrl+X idu unatrag i naprijed kroz povijest naredbi**, pa Ctrl+X tamo
ne izrezuje.

### U konzoli (Ctrl+O)

Tekst odaberite povlačenjem miša ili dvostrukim klikom na riječ. Zatim:

| Za          | Pritisnite                                                                         |
|-------------|------------------------------------------------------------------------------------|
| Kopiranje   | Ctrl+Ins ili Ctrl+C kad se ne izvodi nijedan program                               |
| Lijepljenje | Tipku za lijepljenje vašeg terminala (obično Ctrl+Shift+V) ili klik srednjom tipkom |

Kad se u konzoli izvodi program, Ctrl+C odlazi tom programu (obično da ga zaustavi), kako i očekujete. Tekst koji
zalijepite također odlazi programu koji se izvodi.

### Ostali načini kopiranja

- **Kalkulator**: gumb *Kopiraj* (Classic) i *Kalkulator > Kopiraj* (svako lice) stavljaju rezultat u međuspremnik.
- **Snimač zaslona** (Alt+Shift+Ins): pomaknite i veličinu područja podesite strelicama i Shift+strelicama, zatim
  pritisnite Enter da se taj dio zaslona kopira kao tekst -- ili područje označite povlačenjem mišem pa se kopira
  kad otpustite tipku. Esc ili desni klik izlazi bez kopiranja.
- **Zbroj stupca** (Alt+Ins u uređivaču, s uključenim okomitim blokovima): zbraja brojeve u označenom stupcu i
  stavlja ukupan zbroj u međuspremnik.

## Miš i primarni odabir

Na Linuxu zapravo postoje dva međuspremnika:

- **međuspremnik**, koji puni Kopiraj, a čita Zalijepi;
- **primarni odabir**, koji se puni samim odabirom teksta, a lijepi se srednjom tipkom miša.

Navigator slijedi isti običaj. Kad povučete preko teksta u uređivaču, konzoli ili retku za unos, on postaje
primarni odabir, a **klik srednjom tipkom** lijepi primarni odabir. **Dvostruki klik** odabire riječ.

Budući da Navigator sam koristi miš, odabir mišem vašeg terminala nedostupan je dok Navigator radi. Da biste ga
ipak koristili (za odabir teksta na način terminala ili za izbornik desnog klika), **držite Shift** dok povlačite
ili klikate. To radi u većini terminala.

## Lijepljenje vašeg terminala

Vaš terminal ima vlastitu tipku za lijepljenje, obično **Ctrl+Shift+V**, i stavku Zalijepi u svojem izborniku. To
lijepljenje obavlja terminal: upisuje međuspremnik radne površine u Navigator kao da ste ga sami utipkali. Radi
bez obzira na postavke Navigatora i bez obzira je li instaliran alat za međuspremnik.

Zato lijepljenje teksta kopiranog u drugom programu može raditi bez problema, a kopiranje *iz* Navigatora ne:
prvi smjer je posao terminala, drugi Navigatora.

## Postavka „Koristi sustavski međuspremnik“

**Mogućnosti > Konfiguracija > Postavke sustava > Koristi sustavski međuspremnik**

- **Uključeno** (zadano): Kopiranje stavlja tekst u međuspremnik vaše radne površine, pa ga drugi programi mogu
  zalijepiti, a Lijepljenje čita međuspremnik radne površine.
- **Isključeno**: Navigator vodi vlastiti, privatni međuspremnik, kao DOS Navigator. Ništa što kopirate ne
  napušta Navigator. Lijepljenje vašeg terminala (Ctrl+Shift+V) i dalje unosi što god međuspremnik radne površine
  sadrži.

Navigator uvijek čuva vlastitu kopiju onoga što ste zadnje kopirali, ma kako ovo bilo postavljeno.

## Napomene o terminalima

Neki terminali zadržavaju tipke za sebe prije nego ih Navigator uopće vidi, a razlikuju se i po tome dopuštaju li
programu da koristi međuspremnik.

| Terminal                                  | Uzima za sebe                                 | Dopušta Navigatoru međuspremnik  | Što učiniti                              |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopiranje: da. Lijepljenje: prije pita vas | Odvežite tipke (dolje)         |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (ne može se promijeniti)  | Ne                               | Instalirajte alat za međuspremnik; koristite Ctrl+C/X/V |
| **PyCharm i drugi JetBrains terminali**   | –                                             | Ne                               | Instalirajte alat za međuspremnik        |

### Ghostty

Ghostty zadano koristi **Ctrl+Ins** za kopiranje vlastitog odabira i **Shift+Ins** za lijepljenje primarnog
odabira, pa te tipke nikad ne dođu do Navigatora. Koristi i Shift+PgUp, Shift+PgDn, Shift+Home i Shift+End za
pomicanje, što uređivaču treba za označavanje teksta. Dodajte ovo u Ghosttyjevu konfiguracijsku datoteku i ponovno
ga pokrenite (zatvorite svaki prozor; nova kartica nije dovoljna):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

U samom Ghosttyju i dalje možete kopirati i lijepiti s Ctrl+Shift+C i Ctrl+Shift+V.

Ghostty traži dopuštenje prije nego program smije *čitati* međuspremnik. Ako nemate instaliran alat za
međuspremnik, Navigator ne čeka vaš odgovor nego umjesto toga zalijepi vlastitu zadnju kopiju. Da Navigator smije
čitati međuspremnik bez pitanja, dodajte:

```
clipboard-read = allow
```

Koje tipke Ghostty veže vidite naredbom `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Ovi terminali svi su izgrađeni na istoj biblioteci (VTE), koja sama obrađuje **Ctrl+Ins** (kopiranje) i
**Shift+Ins** (lijepljenje primarnog odabira). Ne postoji postavka koja bi te tipke vratila, pa umjesto njih
koristite **Ctrl+C / Ctrl+X / Ctrl+V** (ili Ctrl+Alt+C / X / V).

Oni također zanemaruju zahtjeve programa za korištenje međuspremnika, pa je **za kopiranje iz Navigatora potreban
alat za međuspremnik**.

U **xfce4-terminalu** otvorite i *Edit > Preferences > Advanced* te uključite **Disable all menu access keys** i
**Disable menu shortcut key**. Inače terminal otvara vlastite izbornike na Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H i F10, koje koristi Navigator. To nema veze s međuspremnikom, ali je sljedeće na što biste naišli.

### PyCharm i drugi JetBrains IDE-ovi

Ugrađeni terminal zanemaruje zahtjeve programa za korištenje međuspremnika, pa instalirajte alat za međuspremnik.
S isključenim *Koristi sustavski međuspremnik* kopiranje i lijepljenje unutar Navigatora radi i bez njega.

## Bez alata za međuspremnik

Navigator radi i bez instaliranog alata za međuspremnik:

- Kopiranje i lijepljenje **unutar Navigatora** rade. Kad se međuspremnik radne površine ne može pročitati,
  Navigator lijepi vlastitu zadnju kopiju. Kad se to prvi put dogodi, poruka predlaže instaliranje alata za
  međuspremnik.
- Kopiranje **iz Navigatora** u druge programe radi samo ako vaš terminal prihvati zahtjev (Ghostty prihvaća;
  xfce4-terminal, GNOME Terminal i PyCharm ne).
- Lijepljenje **u Navigator** iz drugih programa uvijek radi tipkom za lijepljenje vašeg terminala (Ctrl+Shift+V).

Kvaka je u tome što Lijepljenje u Navigatoru tada može zalijepiti ono što ste *zadnje kopirali u Navigatoru*, a ne
ono što ste u međuvremenu kopirali u drugom programu.

## Na udaljenom poslužitelju preko ssh-a

Kad Navigator pokrećete na drugom računalu preko ssh-a, on radi *tamo*, ali međuspremnik koji želite je na
*vašem* računalu. Alat za međuspremnik na poslužitelju sam ne može pomoći: poslužitelj nema radnu površinu, pa
`xclip` tamo nema kamo staviti tekst. Postoje tri načina da se premosti taj jaz i možete koristiti više njih.

**Kopiranje i lijepljenje unutar Navigatora uvijek radi**, što god podesili. Kad se međuspremnik na vašem računalu
ne može dosegnuti, Navigator lijepi vlastitu zadnju kopiju.

### Lijepljenje unutra: tipka za lijepljenje vašeg terminala

Lijepljenje vašeg terminala (obično **Ctrl+Shift+V** ili njegov izbornik) upisuje vaš lokalni međuspremnik u ssh
sesiju. Ne treba nikakvu postavu i najbrži je način da unesete tekst sa svojeg računala, jer ništa ne mora putovati
natrag da bi se dohvatilo. Navigatorove tipke za lijepljenje potrebne su samo za tekst koji ste kopirali unutar
Navigatora.

### Kopiranje van: vaš terminal (OSC 52)

Navigator traži od vašeg lokalnog terminala da stavi kopirani tekst u vaš međuspremnik, koristeći mogućnost
terminala zvanu OSC 52. Zahtjev putuje niz ssh vezu kao i svaki drugi izlaz, pa ne treba ništa na poslužitelju.
Hoće li raditi ovisi o vašem **lokalnom** terminalu:

| Terminal                                  | Kopiranje van                                    |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Radi                                             |
| kitty                                     | Radi (`clipboard_control` mora dopuštati `write-clipboard`, kao što zadano dopušta) |
| Alacritty                                 | Radi (`osc52` u `[terminal]` ne smije biti `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Nije podržano; koristite X11 prosljeđivanje (dolje) |
| PyCharm i drugi JetBrains terminali       | Nije podržano                                    |

Da biste isprobali terminal bez Navigatora, pokrenite ovo na poslužitelju, a zatim zalijepite na svojem računalu:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Ako `hello` stigne, radi i kopiranje iz Navigatora. Ako ne stigne, vaš terminal zanemaruje OSC 52.

OSC 52 može i *čitati* međuspremnik, ali većina terminala to odbija ili prije pita vas, pa za lijepljenje unutra
koristite tipku za lijepljenje terminala.

### Oba smjera: X11 prosljeđivanje

ssh može prenositi X11 veze s poslužitelja natrag na vaše računalo. Poslužitelj tada dobiva `DISPLAY` koji vodi do
vaše radne površine, a Navigatorov alat za međuspremnik na poslužitelju dolazi do **vašeg** međuspremnika, za
kopiranje i za lijepljenje, što god vaš terminal podržavao.

Potrebno je:

- **Na vašem računalu**: X poslužitelj. Svaka X11 radna površina ga ima; na Waylandu to radi XWayland i dijeli
  međuspremnik s Wayland programima.
- **Na poslužitelju**: `xclip` (ili `xsel`) i `xauth` (`sudo apt install xclip xauth` ili `sudo dnf install xclip
  xorg-x11-xauth`) te `X11Forwarding yes` u `/etc/ssh/sshd_config`, što većina distribucija već postavlja.
  Provjerite s `sudo sshd -T | grep -i x11forwarding`.

Zatim se spojite s **`-Y`**:

```sh
ssh -Y user@server
```

Prvi put možete vidjeti `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. To je bezopasno: `xauth`
stvara datoteku i poruka se ne vraća. Da provjerite radi li:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Navigator pokrenite iz te iste sesije, s uključenim *Koristi sustavski međuspremnik*. Da se X11 prosljeđuje svaki
put kad se spojite na taj poslužitelj, dodajte ovo u `~/.ssh/config` na svojem računalu:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Što je dobro znati:

- **Sigurnost.** `-Y` povjerava poslužitelju vašu X sesiju: program na njemu, ili bilo tko s root pristupom tamo,
  može čitati vaše pritiske tipki, vaš zaslon i vaš međuspremnik dok ste spojeni. Koristite ga samo s
  poslužiteljima kojima vjerujete. Obični `-X` ograničava poslužitelj, ali ograničenje može i `xclipu` onemogućiti
  čitanje vašeg međuspremnika, pa lijepljenje možda neće raditi.
- **Lijepljenje kratko kasni.** Svako Navigatorovo lijepljenje pokreće `xclip` na poslužitelju, koji dohvaća vaš
  međuspremnik preko mreže. Nekoliko stotina milisekundi uobičajeno je preko interneta. Tipka za lijepljenje vašeg
  terminala izbjegava taj put. Ako dohvat traje dulje od 2 sekunde, Navigator odustaje i lijepi vlastitu zadnju
  kopiju.
- **Kopija može nestati kad se odspojite.** `xclip` poslužuje kopirani tekst s poslužitelja, pa ga zalijepite
  negdje na svojem računalu prije odjave ako vam poslije treba.

### U tmuxu ili screenu

Unutar **tmuxa** neka tmux prosljeđuje OSC 52 zahtjeve za kopiranje vašem terminalu dodavanjem ovoga u
`~/.tmux.conf`:

```
set -g set-clipboard on
```

X11 prosljeđivanje u tmuxu radi dok god je tmux sesija pokrenuta iz ssh sesije s prosljeđivanjem. Sesija stvorena
ranije, ili ponovno spojena iz nove veze, zadržava stari `DISPLAY`. Ondje pokrenite `export DISPLAY=...` s novom
vrijednošću ili pokrenite Navigator u novom tmux prozoru.

Ako terminal ispisuje nesuvisle znakove kad kopirate, put preko terminala možete isključiti pokretanjem Navigatora s
`NAVKIT_CLIPBOARD=off nav`.

## Rješavanje problema

**Kopiranje ne radi ništa ili tekst ne stiže u druge programe.**
Nije instaliran alat za međuspremnik, a vaš terminal zanemaruje Navigatorov zahtjev. Instalirajte `xclip` ili
`wl-clipboard` (vidi [Brzi početak](#brzi-početak)).

**Lijepljenje lijepi stari tekst, a ne ono što sam upravo kopirao u drugom programu.**
Navigator nije mogao pročitati međuspremnik radne površine i upotrijebio je vlastitu zadnju kopiju. Instalirajte
alat za međuspremnik. U Ghosttyju možete i postaviti `clipboard-read = allow`. Do tada koristite tipku za
lijepljenje svojeg terminala (Ctrl+Shift+V).

**Shift+Ins lijepi nešto drugo nego Ctrl+V.**
Vaš je terminal uhvatio Shift+Ins i zalijepio *primarni odabir* (zadnji tekst koji ste bilo gdje istaknuli) umjesto
međuspremnika. U Ghosttyju ga odvežite kao gore. U xfce4-terminalu i GNOME Terminalu koristite Ctrl+V.

**Tipka ne radi uopće ništa.**
Vaš terminal ili radna površina vjerojatno zadržava tu tipku. Iz izvornog koda Navigatora možete vidjeti što
zapravo stiže:

```sh
./venv/bin/python tools/keyprobe.py
```

Pritisnite tipku. Ako se ništa ne ispiše, terminal ju je zadržao. Za izlaz dvaput pritisnite `q`. Koristite drugu
od gore navedenih tipki ili povežite vlastitu (sljedeći odjeljak).

**Preko ssh-a kopirani tekst nikad ne stiže na moje računalo.**
Poslužitelj nema radnu površinu, a vaš lokalni terminal zanemaruje OSC 52. Koristite X11 prosljeđivanje
(`ssh -Y`) ili terminal koji podržava OSC 52; vidi [Na udaljenom poslužitelju preko ssh-a](#na-udaljenom-poslužitelju-preko-ssh-a).

**Preko ssh-a lijepljenje traje trenutak.**
S X11 prosljeđivanjem svako lijepljenje dohvaća vaš međuspremnik preko mreže. Za tekst sa svojeg računala koristite
tipku za lijepljenje terminala (Ctrl+Shift+V); ona ne treba put tamo-amo.

**U jednom terminalu radi, a u drugom ne.**
To je očekivano. Provjerite taj terminal u [Napomene o terminalima](#napomene-o-terminalima).

## Promjena tipki

Svaka je tipka vaša za promjenu u **Mogućnosti > Konfiguracija > Prečaci tipkovnice** ili u
`~/.config/navigator/keybindings.ini`. Naredba može imati više tipki, odvojenih zarezima:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Tipka u istom kontekstu može pripadati samo jednoj naredbi. Da biste Ctrl+C dali nečem drugom u uređivaču, prvo ga
oduzmite naredbi `clipboard_copy`.

Navigator pri prvom pokretanju zapisuje datoteku sa svim zadanim vrijednostima i zadržava što je u njoj napisano.
Ako je vaša datoteka starija od promjene zadanih vrijednosti, zadržava vaše stare tipke. Odaberite naredbu u
dijaloškom okviru Prečaci tipkovnice i pritisnite **Zadano** da biste uzeli nove.
