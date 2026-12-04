# Kopiointi ja liittäminen Navigatorissa

Kopioiminen ja liittäminen päätteessä toimivassa ohjelmassa on vaikeampaa kuin miltä se näyttää. Navigatorilla ei
ole omaa ikkunaa, joten se ei voi puhua työpöytäsi leikepöydälle suoraan, kuten graafinen muokkain. Siihen on kaksi
tietä:

- **Pieni leikepöytätyökalu**, joka on asennettu tietokoneellesi (`xclip` tai `xsel` X11:ssä, `wl-clipboard`
  Waylandissa). Navigator antaa tekstin työkalulle, ja työkalu panee sen leikepöydälle. Tämä on luotettava tapa.
- **Pääte.** Navigator voi pyytää päätettä panemaan tekstin leikepöydälle tai lukemaan sen sieltä. Jotkin päätteet
  tekevät niin, jotkin kysyvät ensin sinulta, ja jotkin ohittavat pyynnön kokonaan.

Lisäksi päätteet pitävät joitakin näppäimiä itsellään, joten näppäin, joka kopioi yhdessä päätteessä, ei ehkä
koskaan tavoita Navigatoria toisessa. Tämä opas selittää, mikä toimii missäkin ja miten kaiken saa toimimaan.

## Pikaopas

1. **Asenna leikepöytätyökalu.** Selvitä ensin, millaista työpöytäistuntoa käytät:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Asenna sitten sille sopiva työkalu:

   | Istunto   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` toimii yhtä hyvin kuin `xclip`; tarvitset vain toisen niistä.

2. **Käytä muokkaimessa näppäimiä Ctrl+C, Ctrl+X ja Ctrl+V.** Ne toimivat kaikissa tähän mennessä kokeilluissa
   päätteissä.

3. **Jos käytät Ghosttya**, lisää nämä rivit tiedostoon `~/.config/ghostty/config` (tai `config.ghostty`) ja
   käynnistä Ghostty uudelleen:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Useimmat eivät tarvitse muuta. Loppu tästä oppaasta on tämän taustatietoa. Käytätkö Navigatoria palvelimella ssh:n
yli? Katso [Etäpalvelimella ssh:n yli](#etäpalvelimella-sshn-yli).

## Näppäimet

Näppäimet riippuvat siitä, missä kohtaa Navigatoria olet.

### Muokkaimessa (F4)

| Tehtävä                                    | Paina                               |
|--------------------------------------------|-------------------------------------|
| Kopioi                                     | **Ctrl+C**, Ctrl+Ins tai Ctrl+Alt+C |
| Leikkaa                                    | **Ctrl+X**, Shift+Del tai Ctrl+Alt+X |
| Liitä                                      | **Ctrl+V**, Shift+Ins tai Ctrl+Alt+V |
| Poista merkitty lohko kopioimatta sitä     | Ctrl+Del                            |

Kaikki neljä ovat myös *Muokkain*-valikon alussa (valikkorivillä, kun muokkain on aktiivinen).

Kopioi ja Leikkaa toimivat merkityllä lohkolla. Lohkon merkitset pitämällä Shiftiä alhaalla kohdistinta siirtäessäsi
tai vetämällä hiirellä.

Näppäinjoukkoja on kolme, koska mikään yksittäinen joukko ei toimi kaikkialla:

- **Ctrl+Ins / Shift+Del / Shift+Ins** ovat alkuperäisen DOS Navigatorin näppäimet. Jotkin päätteet pitävät Ctrl+Insin
  ja Shift+Insin itsellään (katso [Päätteiden huomautuksia](#päätteiden-huomautuksia)).
- **Ctrl+C / Ctrl+X / Ctrl+V** ovat näppäimet, joita kaikki muut ohjelmat käyttävät.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** ovat varajoukko siltä varalta, että pääte tai työpöytä ottaa kaksi
  muuta.

> **Tuletko DOS Navigatorista?** Sen muokkaimessa Ctrl+C, Ctrl+X ja Ctrl+V olivat Page Down, kohdistin alas ja
> lisäys-/korvaustilan vaihto (WordStar-näppäimet). Navigator käyttää niitä leikepöytään. PgDn, Down ja Ins tekevät
> yhä nuo tehtävät. Muitakaan WordStar-näppäimiä (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S ja niin edelleen) ei ole sidottu
> oletuksena; lataa `keybindings_wordstar.ini` kohdasta Valinnat > Määritykset > Näppäinsidokset > Lataa saadaksesi
> ne takaisin, tai `keybindings_dn151.ini` saadaksesi myös DN:n Ctrl+C/X/V.

### Valintaikkunoiden syöttöriveillä ja komentorivillä

| Tehtävä | Paina                                                                                                    |
|---------|----------------------------------------------------------------------------------------------------------|
| Kopioi  | Ctrl+Ins: kopioi valinnan tai koko rivin, jos mitään ei ole valittu. Ctrl+C kopioi valinnan.             |
| Leikkaa | Shift+Del                                                                                                |
| Liitä   | Shift+Ins tai Ctrl+V                                                                                     |

Rivillä olevan tekstin valitset pitämällä Shiftiä alhaalla kohdistinta siirtäessäsi tai vetämällä hiirellä.

Paneelien alla olevalla komentorivillä **Ctrl+E ja Ctrl+X selaavat komentohistoriaa taaksepäin ja eteenpäin**, joten
Ctrl+X ei leikkaa siellä.

### Konsolissa (Ctrl+O)

Valitse teksti vetämällä hiirellä tai kaksoisnapsauta sanaa. Sen jälkeen:

| Tehtävä | Paina                                                                          |
|---------|--------------------------------------------------------------------------------|
| Kopioi  | Ctrl+Ins tai Ctrl+C, kun mikään ohjelma ei ole käynnissä                       |
| Liitä   | Päätteesi oma liitysnäppäin (yleensä Ctrl+Shift+V) tai keskinapsautus          |

Kun konsolissa on ohjelma käynnissä, Ctrl+C menee sille ohjelmalle (yleensä sen pysäyttämiseksi), kuten odottaisit.
Myös liittämäsi teksti menee käynnissä olevalle ohjelmalle.

### Muita tapoja kopioida

- **Laskin**: painike *Kopioi* (Classic) ja *Laskin > Kopioi* (kaikki ulkoasut) panevat tuloksen leikepöydälle.
- **Näytön kaappaus** (Alt+Shift+Ins): siirrä ja mitoita alue nuolilla ja Shift+nuolilla ja paina sitten Enter
  kopioidaksesi kyseisen osan näytöstä tekstinä -- tai vedä alue hiirellä, jolloin se kopioidaan, kun päästät irti.
  Esc tai oikea napsautus poistuu kopioimatta.
- **Sarakkeen summa** (Alt+Ins muokkaimessa, kun pystylohkot ovat käytössä): laskee yhteen merkityn sarakkeen luvut
  ja panee summan leikepöydälle.

## Hiiri ja ensisijainen valinta

Linuxissa leikepöytiä on oikeastaan kaksi:

- **leikepöytä**, jonka Kopioi täyttää ja jota Liitä lukee;
- **ensisijainen valinta** (primary selection), jonka täyttää pelkkä tekstin valitseminen ja joka liitetään
  hiiren keskipainikkeella.

Navigator noudattaa samaa käytäntöä. Kun vedät tekstin yli muokkaimessa, konsolissa tai syöttörivillä, siitä tulee
ensisijainen valinta, ja **keskinapsautus** liittää ensisijaisen valinnan. **Kaksoisnapsautus** valitsee sanan.

Koska Navigator käyttää itse hiirtä, päätteesi oma hiirivalinta ei ole käytettävissä Navigatorin ollessa käynnissä.
Voit silti käyttää sitä (valitaksesi tekstin päätteen tapaan tai avataksesi sen oikean napsautuksen valikon)
**pitämällä Shiftiä alhaalla** vetäessäsi tai napsauttaessasi. Se toimii useimmissa päätteissä.

## Päätteesi oma liittäminen

Päätteessäsi on oma liitysnäppäin, yleensä **Ctrl+Shift+V**, sekä Liitä-kohta sen valikossa. Sen liittämisen tekee
pääte: se kirjoittaa työpöydän leikepöydän sisällön Navigatoriin ikään kuin olisit kirjoittanut sen itse. Se toimii
Navigatorin asetuksista riippumatta ja siitä riippumatta, onko leikepöytätyökalu asennettu.

Siksi toisessa ohjelmassa kopioidun tekstin liittäminen voi toimia moitteetta, vaikka kopioiminen Navigatorista
*ulos* ei toimi: ensimmäinen suunta on päätteen tehtävä, jälkimmäinen Navigatorin.

## Asetus ”Järjestelmän leikepöytä”

**Valinnat > Määritykset > Järjestelmän asetukset > Järjestelmän leikepöytä**

- **Päällä** (oletus): Kopioi panee tekstin työpöydän leikepöydälle, jotta muut ohjelmat voivat liittää sen, ja
  Liitä lukee työpöydän leikepöydän.
- **Pois**: Navigator pitää omaa yksityistä leikepöytäänsä, kuten DOS Navigator. Mikään kopioimasi ei poistu
  Navigatorista. Päätteesi oma liittäminen (Ctrl+Shift+V) tuo silti sisään sen, mitä työpöydän leikepöydällä on.

Navigator pitää aina oman kopionsa viimeksi kopioimastasi riippumatta siitä, kumpi asetus on käytössä.

## Päätteiden huomautuksia

Jotkin päätteet pitävät näppäimiä itsellään ennen kuin Navigator näkee ne, ja ne eroavat siinä, sallivatko ne
ohjelman käyttää leikepöytää.

| Pääte                                     | Ottaa itselleen                               | Sallii Navigatorin käyttää leikepöytää | Mitä tehdä                                    |
|-------------------------------------------|-----------------------------------------------|----------------------------------------|-----------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopiointi: kyllä. Liittäminen: kysyy ensin | Vapauta näppäimet (alla)                  |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (ei muutettavissa)        | Ei                                     | Asenna leikepöytätyökalu; käytä Ctrl+C/X/V    |
| **PyCharm ja muut JetBrainsin päätteet**  | –                                             | Ei                                     | Asenna leikepöytätyökalu                      |

### Ghostty

Oletuksena Ghostty käyttää **Ctrl+Insiä** oman valintansa kopioimiseen ja **Shift+Insiä** ensisijaisen valinnan
liittämiseen, joten nämä näppäimet eivät koskaan tavoita Navigatoria. Se käyttää myös Shift+PgUpia, Shift+PgDniä,
Shift+Homea ja Shift+Endiä vierittämiseen, vaikka muokkain tarvitsee niitä tekstin merkitsemiseen. Lisää tämä
Ghostty-asetustiedostoon ja käynnistä Ghostty uudelleen (sulje jokainen ikkuna; uusi välilehti ei riitä):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Voit yhä kopioida ja liittää itse Ghostty-päätteessä näppäimillä Ctrl+Shift+C ja Ctrl+Shift+V.

Ghostty kysyy lupaa, ennen kuin ohjelma saa *lukea* leikepöytää. Jos leikepöytätyökalua ei ole asennettu, Navigator
ei odota vastaustasi vaan liittää oman viimeisen kopionsa. Jotta Navigator voi lukea leikepöydän kysymättä, lisää:

```
clipboard-read = allow
```

Näet, mitkä näppäimet Ghostty on sitonut, komennolla `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Nämä päätteet on kaikki rakennettu samalle kirjastolle (VTE), joka käsittelee **Ctrl+Insin** (kopioi) ja
**Shift+Insin** (liitä ensisijainen valinta) itse. Näiden näppäinten antamiseen takaisin ei ole asetusta, joten
käytä niiden sijaan näppäimiä **Ctrl+C / Ctrl+X / Ctrl+V** (tai Ctrl+Alt+C / X / V).

Ne myös ohittavat ohjelman pyynnöt käyttää leikepöytää, joten Navigatorista ulos kopioimiseen **tarvitaan
leikepöytätyökalu**.

Ota **xfce4-terminalissa** lisäksi avaamalla *Edit > Preferences > Advanced* käyttöön **Disable all menu access
keys** ja **Disable menu shortcut key**. Muuten pääte avaa omia valikkojaan näppäimillä Alt+E, Alt+F, Alt+V, Alt+T,
Alt+B, Alt+H ja F10, joita Navigator käyttää. Tällä ei ole mitään tekemistä leikepöydän kanssa, mutta se on seuraava
asia, johon törmäisit.

### PyCharm ja muut JetBrains-IDE:t

Sisäänrakennettu pääte ohittaa ohjelman pyynnöt käyttää leikepöytää, joten asenna leikepöytätyökalu. Kun
*Järjestelmän leikepöytä* on pois päältä, kopioiminen ja liittäminen Navigatorin sisällä toimii ilman sitä.

## Ilman leikepöytätyökalua

Navigator toimii ilman asennettua leikepöytätyökalua:

- Kopioiminen ja liittäminen **Navigatorin sisällä** toimivat. Kun työpöydän leikepöytää ei voi lukea, Navigator
  liittää oman viimeisen kopionsa. Ensimmäisellä kerralla viesti ehdottaa leikepöytätyökalun asentamista.
- Kopioiminen **Navigatorista ulos** muihin ohjelmiin toimii vain, jos pääte hyväksyy pyynnön (Ghostty hyväksyy;
  xfce4-terminal, GNOME Terminal ja PyCharm eivät).
- Liittäminen **Navigatoriin** muista ohjelmista toimii aina päätteesi omalla liitysnäppäimellä (Ctrl+Shift+V).

Ongelma on, että Navigatorin Liitä voi silloin liittää sen, minkä *viimeksi kopioit Navigatorissa*, eikä sitä, minkä
olet sen jälkeen kopioinut toisessa ohjelmassa.

## Etäpalvelimella ssh:n yli

Kun ajat Navigatoria toisella koneella ssh:n yli, Navigator toimii *siellä*, mutta haluamasi leikepöytä on *sinun*
tietokoneellasi. Palvelimen leikepöytätyökalu ei yksin auta: palvelimella ei ole työpöytää, joten sen `xclip`illä ei
ole minne panna tekstiä. Kuilun yli on kolme siltaa, ja voit käyttää useampaa kuin yhtä.

**Kopioiminen ja liittäminen Navigatorin sisällä toimii aina**, mitä tahansa asetatkin. Kun tietokoneesi leikepöytää
ei voi tavoittaa, Navigator liittää oman viimeisen kopionsa.

### Liittäminen sisään: päätteesi liitysnäppäin

Päätteesi oma liittäminen (yleensä **Ctrl+Shift+V** tai sen valikko) kirjoittaa paikallisen leikepöytäsi ssh-istuntoon.
Se ei vaadi asetuksia ja on nopein tapa tuoda tekstiä tietokoneeltasi, koska mitään ei tarvitse kuljettaa takaisin
noutamista varten. Navigatorin omia Liitä-näppäimiä tarvitaan vain Navigatorissa kopioidulle tekstille.

### Kopioiminen ulos: pääte (OSC 52)

Navigator pyytää paikallista päätettäsi panemaan kopioidun tekstin leikepöydällesi päätteen ominaisuudella nimeltä
OSC 52. Pyyntö kulkee ssh-yhteyttä pitkin kuten mikä tahansa muu tuloste, joten se ei vaadi mitään palvelimelta.
Toimiiko se, riippuu **paikallisesta** päätteestäsi:

| Pääte                                     | Kopiointi ulos                                   |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Toimii                                           |
| kitty                                     | Toimii (`clipboard_control`in on sallittava `write-clipboard`, kuten se oletuksena sallii) |
| Alacritty                                 | Toimii (`osc52` kohdassa `[terminal]` ei saa olla `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Ei tuettu; käytä X11-välitystä (alla)            |
| PyCharm ja muut JetBrainsin päätteet      | Ei tuettu                                        |

Päätteesi voit kokeilla ilman Navigatoria ajamalla tämän palvelimella ja liittämällä sitten tietokoneellasi:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Jos `hello` saapuu perille, myös Navigatorista kopioiminen toimii. Jos ei, pääte ohittaa OSC 52:n.

OSC 52 voi myös *lukea* leikepöytää, mutta useimmat päätteet kieltäytyvät tai kysyvät ensin, joten sisään
liittämiseen kannattaa käyttää päätteen liitysnäppäintä.

### Molempiin suuntiin: X11-välitys

ssh voi kuljettaa X11-yhteyksiä palvelimelta takaisin tietokoneellesi. Palvelin saa silloin `DISPLAY`-arvon, joka
johtaa työpöydällesi, ja Navigatorin leikepöytätyökalu palvelimella tavoittaa **sinun** leikepöytäsi sekä kopioimista
että liittämistä varten, mitä pääte sitten tukeekin.

Tarvitset:

- **Tietokoneellesi**: X-palvelimen. Jokaisessa X11-työpöydässä on sellainen; Waylandissa XWayland hoitaa asian ja
  jakaa leikepöydän Wayland-ohjelmien kanssa.
- **Palvelimelle**: `xclip` (tai `xsel`) ja `xauth` (`sudo apt install xclip xauth` tai `sudo dnf install xclip
  xorg-x11-xauth`) sekä `X11Forwarding yes` tiedostossa `/etc/ssh/sshd_config`, minkä useimmat jakelut jo
  asettavat. Tarkista komennolla `sudo sshd -T | grep -i x11forwarding`.

Muodosta sitten yhteys valitsimella **`-Y`**:

```sh
ssh -Y user@server
```

Ensimmäisellä kerralla saatat nähdä viestin `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Se on
vaaraton: `xauth` luo tiedoston, eikä viesti palaa. Toimivuuden tarkistat näin:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Käynnistä Navigator samasta istunnosta niin, että *Järjestelmän leikepöytä* on päällä. Jos haluat välittää X11:n
joka kerta, kun otat yhteyden kyseiseen palvelimeen, lisää tämä tiedostoon `~/.ssh/config` omalla tietokoneellasi:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Hyvä tietää:

- **Turvallisuus.** `-Y` antaa palvelimelle luottamuksen X-istuntoosi: sen ohjelma tai kuka tahansa siellä
  pääkäyttäjänä voi lukea näppäinpainalluksesi, näyttösi ja leikepöytäsi yhteyden ollessa auki. Käytä sitä vain
  palvelimilla, joihin luotat. Pelkkä `-X` rajoittaa palvelinta, mutta rajoitus voi myös estää `xclip`iä lukemasta
  leikepöytääsi, jolloin liittäminen ei ehkä toimi.
- **Liittämisessä on pieni viive.** Jokainen Navigatorin liittäminen käynnistää `xclip`in palvelimella, joka noutaa
  leikepöytäsi verkon yli. Muutama sata millisekuntia on normaalia internetin yli. Päätteesi liitysnäppäin välttää
  edestakaisen matkan. Jos noutaminen kestää yli 2 sekuntia, Navigator luovuttaa ja liittää oman viimeisen kopionsa.
- **Kopio voi kadota yhteyden katketessa.** `xclip` tarjoaa kopioitua tekstiä palvelimelta, joten liitä se
  johonkin omalla tietokoneellasi ennen uloskirjautumista, jos tarvitset sen sen jälkeen.

### tmuxissa tai screenissä

**tmuxissa** anna tmuxin välittää OSC 52 -kopiointipyynnöt päätteellesi lisäämällä tämä tiedostoon `~/.tmux.conf`:

```
set -g set-clipboard on
```

X11-välitys toimii tmuxissa, kunhan tmux-istunto on käynnistetty ssh-istunnosta, jossa välitys on päällä.
Aiemmin luotu tai uudesta yhteydestä uudelleen liitetty istunto säilyttää vanhan `DISPLAY`-arvon. Aja siellä
`export DISPLAY=...` uudella arvolla tai käynnistä Navigator uudessa tmux-ikkunassa.

Jos pääte tulostaa roskaa kopioidessasi, voit kytkeä päätteen kautta kulkevan tien pois käynnistämällä Navigatorin
komennolla `NAVKIT_CLIPBOARD=off nav`.

## Vianetsintä

**Kopioi ei tee mitään, tai teksti ei saavu muihin ohjelmiin.**
Leikepöytätyökalua ei ole asennettu, ja pääte ohittaa Navigatorin pyynnön. Asenna `xclip` tai `wl-clipboard`
(katso [Pikaopas](#pikaopas)).

**Liitä liittää vanhaa tekstiä, ei sitä, minkä juuri kopioin toisessa ohjelmassa.**
Navigator ei voinut lukea työpöydän leikepöytää ja käytti omaa viimeistä kopiotaan. Asenna leikepöytätyökalu.
Ghosttyssa voit myös asettaa `clipboard-read = allow`. Siihen asti käytä päätteesi liitysnäppäintä (Ctrl+Shift+V).

**Shift+Ins liittää eri asian kuin Ctrl+V.**
Pääte sieppasi Shift+Insin ja liitti *ensisijaisen valinnan* (viimeksi missä tahansa korostamasi tekstin)
leikepöydän sijaan. Ghosttyssa vapauta näppäin yllä kuvatulla tavalla. xfce4-terminalissa ja GNOME Terminalissa
käytä Ctrl+V:tä.

**Näppäin ei tee mitään.**
Pääte tai työpöytä todennäköisesti pitää kyseisen näppäimen itsellään. Navigatorin lähdekoodikopiosta näet, mitä
oikeasti saapuu:

```sh
./venv/bin/python tools/keyprobe.py
```

Paina näppäintä. Jos mitään ei tulostu, pääte piti sen. Lopeta painamalla `q` kahdesti. Käytä jotakin muuta yllä
lueteltua näppäintä tai sido oma (seuraava osa).

**Ssh:n yli kopioitu teksti ei koskaan saavu tietokoneelleni.**
Palvelimella ei ole työpöytää, ja paikallinen pääte ohittaa OSC 52:n. Käytä X11-välitystä (`ssh -Y`) tai päätettä,
joka tukee OSC 52:ta; katso [Etäpalvelimella ssh:n yli](#etäpalvelimella-sshn-yli).

**Ssh:n yli liittäminen kestää hetken.**
X11-välityksellä jokainen liittäminen noutaa leikepöytäsi verkon yli. Käytä päätteesi liitysnäppäintä
(Ctrl+Shift+V) tietokoneeltasi tulevalle tekstille; se ei tarvitse edestakaista matkaa.

**Se toimii yhdessä päätteessä mutta ei toisessa.**
Se on odotettua. Tarkista kyseinen pääte kohdasta [Päätteiden huomautuksia](#päätteiden-huomautuksia).

## Näppäinten muuttaminen

Jokainen näppäin on sinun muutettavissasi kohdassa **Valinnat > Määritykset > Näppäinsidokset** tai tiedostossa
`~/.config/navigator/keybindings.ini`. Komennolla voi olla useita näppäimiä pilkuilla erotettuina:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Näppäin voi kuulua vain yhdelle komennolle samassa paikassa. Jos haluat antaa Ctrl+C:n muokkaimessa jollekin
muulle, ota se ensin pois komennolta `clipboard_copy`.

Navigator kirjoittaa tiedoston kaikkine oletuksineen, kun se käynnistyy ensimmäisen kerran, ja säilyttää sinne
kirjoitetun. Jos tiedostosi on vanhempi kuin jokin oletusten muutos, se säilyttää vanhat näppäimesi. Valitse
komento Näppäinsidokset-ikkunassa ja paina **Oletus** ottaaksesi uudet käyttöön.
