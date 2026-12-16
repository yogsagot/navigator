# IRC klients

![IRC teikla lūgs: šķierkle juo statusam, kotram kanalam i kotrai privatai sarunai, kanala rindys ar juo dalinīkim blokus i rinda, kurā raksteit](shots/irc-channel.svg)

IRC klients runoj IRC taipat kai mIRC: lūgs kotram teiklam, ar šķierkli teikla statusam i pa vīnai kotram kanalam
i kotrai privatai sarunai. Kanala dalinīki ir saraksteiti blokus juo rindom, i tys, kas īraksteits rindā apakšā,
teik pasaceits redzamajā šķierklē voi izpyldeits, ka tei ir `/command`. *Reiki > Spraudni > IRC klients* satur:

| Īroksts | Kū tys dora |
|---|---|
| *Pīsavīnuot...* | Saglobuots teikls voi īraksteits serveris (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) i segvuords, kuru jimt |
| *Teikli...* | Saglobuotī teikli: jūs serveri, segvuordi, parolis i kanali, kurūs jī īt |
| *Puorsyuteišonys* | Ar DCC sajimtī i nūsyuteitī faili, cik tuoli kotrs ir voi kai tys beidzēs |

Jau attaiseits teikls teik pacelts prīškā, nā attaiseits vēļreiz. Serveris, īraksteits bez porta, teik sasnīgts ar
TLS portā 6697; `+` pyrma porta prosa TLS tymā, i portūs 6697 i 7000 tys ir vysod.

## IRC lūgs

Šķierklis ir augšejā rindā: pyrmuok teikla statuss, tod kanali i privatuos sarunys taidā kuortā, kaidā jūs
attaiseja. Šķierkle, kurā ir kas jauns, ir atzeimuota; kanals, kurā klients vairs nav, ir paruodeits īkovuos. Rinda
zam šķierklem ir kanala tema, a statusā -- serveris i juo aizture.

| Tausteņs | Kū tys dora |
|---|---|
| `Enter` | Pasoka īraksteitū voi izpylda `/command` |
| `Up`, `Down` | Kas itamā šķierklē īraksteits agruok |
| `Tab` | Pabeidz vuordu pyrma kursora: segvuordu (pādejī runuotuoji pyrmī; rindys suokumā ar `: ` aiz juo), `#channel` voi `/command`. Vēļreiz `Tab` pīduovoj nuokamū |
| `PgUp`, `PgDn` | Ritynoj rindys; kod ritynuots augšup, tys, kas atīt, teik skaiteits apakšejā lobajā styurī |
| `Ctrl+End` | Atpakaļ iz jaunuokū rindu |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Nuokamuo šķierkle, īprīkšejuo |
| `Alt+1`...`Alt+9` | Šķierkle ar itū numeru |
| `Ctrl+W` | Aiztaisa šķierkli: kanals teik pamastys, privatuo saruna aizmiersta; statusā teik aiztaiseits lūgs |

Kotra šķierkle patur tū, kas tymā beja pa pusei īraksteits. Lūga izvieļnē *IRC* ir *Īīt kanalā...*, *Attaiseit
privatu sarunu...*, *Segvuords...*, *Prūjom*, *Kanalu saroksts*, šķierklis, *Runuot ar segvuordu* i *Whois
segvuordam* segvuordam zam saroksta kursora, *Savīnuot vēļreiz*, *Atvīnuot* i *Aiztaisit*; `Enter` iz segvuorda
sarokstā attaisa privatu sarunu ar jū. Pīsavīnuota lūga aiztaiseišona pyrmuok vaicoj, tod pamat teiklu ar izīšonys
ziņuojumu.

Rinda, kura nasasuoc ar `/`, teik pasaceita šķierklei. Ituos komandys ir paša klienta; jebkura cyta teik nūsyuteita
serverim taida, kai īraksteita (`/knock #channel` ir `KNOCK #channel`), i `//text` pasoka tekstu kūpā ar
sleipsvītru.

| Komanda | Kū jei dora |
|---|---|
| `/join #channel [key]` | Īīt kanalā (`#` var izlaist); vairuokūs -- ar komatim |
| `/part [#channel] [reason]` | Pamat kanalu |
| `/msg nick text`, `/query nick [text]` | Pasoka kū privati; `/query` attaisa juos šķierkli |
| `/me text` | Dorbeiba: *\* me muoj* |
| `/notice target text`, `/ctcp nick command` | Paziņuojums, CTCP vaicuojums (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Maina segvuordu |
| `/topic [text]` | Ruoda voi īstota kanala temu |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Izmat, aizlīdz (segvuords tūp par `nick!*@*`), obeji |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Dūd voi atjem `@` i `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Režimi; īlyugums |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kas kaids ir; kas ir kanalā; servera kanali |
| `/away [text]`, `/back` | Prūjom ar ziņuojumu, i atpakaļ |
| `/dcc send nick [file]`, `/dcc chat nick` | Nūsyuta failu, pīduovoj tērzeišonu (verīs *DCC* zemuok) |
| `/clear`, `/close` | Iztukšoj šķierkli (ite, nā juos žurnalu); aiztaisa jū |
| `/quit [reason]` | Pamat teiklu; lūgs palīk |
| `/raw line` | Nūsyuta rindu serverim taidu, kaida jei ir |

Trekrokstu i kruosys, kū syuta cyti, ruoda taipat kai mIRC (īstatejums *Ruodeit mIRC kruosys* jūs izslēdz). Kab jūs
syuteitu, rakstit `%B` trekrokstam, `%C` i kruosys numeru kruosai (`%C4red`), `%I` slaprokstam, `%U` apvylkšonai,
`%R` inversejai, `%O`, kab jūs vysus beigtu, i `%%` procentu zeimei: `Ctrl+B` i `Ctrl+K` ir Navigator pošys
tausteni.

Rinda, kurā pīmināts segvuords voi kaids nu *Izceļšonys vuordi*, ir izcalta: jei teik tai īkruosuota, juos
šķierkle atzeimuota, atskan terminala zvons, i, cikom terminals nav prīškā, par tū paziņoj dorbavērsmys
paziņuojums. Privats ziņuojums ari skaituos izcalts.

## Teikli

*Teikli...* ruoda saglobuotūs teiklus, kas globojās failā `networks.toml` spraudņa datu direktorejā
(`~/.local/share/navigator/plugin-data/irc/`). *Pīvīnuot...* i *Lobuot...* attaisa vīnu teiklu:

- *Serveri*: teik raudzeiti piec kuortys, atdaleiti ar komatu, raksteiti taipat, kai jūs pījam *Pīsavīnuot...*.
- *Segvuords* i *Rezerves segvuordi*: jimtais segvuords i tī, kurūs rauga, ka jis ir aizjimts (piec tam segvuords
  ar pīlyktu `_`). Ka tukšs, segvuords ir nu īstatejuma *Segvuords*.
- *Lītuotuojvuords*, *Eistais vuords*: tys, kū ruoda `WHOIS`.
- *SASL*: pīsasaceišona teikla pakolpuojumūs pyrma īīšonys kur nakur -- *PLAIN* ar *Konts* (cytaižuok segvuordu) i juo
  paroli, voi *EXTERNAL* ar klienta *Sertifikats* (PEM fails ar juo atslāgu, kuru uzruoda ari TLS).
- *Servera parole*, *SASL parole* i *NickServ parole*: globojās dorbavērsmys atslāgu saiškī, nikod failā. Bez
  atslāgu saiška nikas nateik globuots, i SASL i NickServ parolis teik vaicuotys, kod teiklam pīsavīnoj.
- *Īīt uzreiz*: kanali, kurūs īīt piec pīsavīnuošonys, atdaleiti ar komatu; `#channel key` kanalam ar atslāgu.
- *Komandys*: teik īraksteitys piec pīsavīnuošonys, pyrma īīšonys kanalūs: `/mode me +x; /msg HostServ ON`,
  atdaleitys ar `;`.
- *Identificētīs NickServ*: piec pīsavīnuošonys NickServ teik nūsyuteits `IDENTIFY` -- teiklam bez SASL.
- *Savīnuot palaižūt*: teiklam pīsavīnoj, kod Navigator suoc dorbu (ka īslāgts īstatejums *Savīnuot palaižūt*).

Savīnuojums, kurs puortryukst, teik taiseits vēļreiz piec gaideišonys, kura ar kotru reizi tūp garuoka, i kanalūs,
kur beja īīts, īīt atkon. Serverim, kurs klusej divejis minotys, vaicoj, voi jis ir tī; ka jis klusej vēļ divejis
minotys, jū pamat i pīsavīnoj atkon. Tys, kas teik syuteits, īt servera tempā, tai ka garu īlīmiejumu naskaita par
plyudynuošonu.

*Īstatejumi > Saglobuot dorbavērsmu* patur kotra teikla lūgu i juo šķierklis: īluodejūt dorbavērsmu, teik
pīsavīnuots atkon i īīts kanalūs atkon.

## Žurnali

Kotrys šķierklis rindys teik raksteitys failā `logs/NETWORK/TAB/YYYY-MM-DD.log` spraudņa datu direktorejā kai
vīnkuoršs teksts, pa rindai -- `12:00:05 <ada> morning all` --, kū ruoda `F3`. Kod šķierkle attaisuos atkon, juos
pādejuos rindys teik nūlaseitys atpakaļ nu juos žurnalu, viers rindys *Rindys nu žurnala*. *Žurnals kotrai
šķierklei* izslēdz žurnalus.

## DCC

DCC syuta failus i tērzeišonys taišni storp diviem klientim, bez servera.

- Par pīduovuotu failu teik vaicuots, nūsaucūt juo nūsaukumu i lelumu. Pījimts, jis nūkreit direktorejā
  *Lejupīluožu direktoreja* -- cytaižuok dorbavērsmys lejupīluožu direktorejā, cytaižuok `downloads` spraudņa datu
  direktorejā --, ar cytu nūsaukumu, ka taids jau ir; ka tī jau ir eisuoks fails ar taidu nūsaukumu, teik prasāts
  juo atlykums.
- `/dcc send nick file` voi *Syuteit ar IRC DCC...* paneļa faila lobuo klikšķa izvieļnē pīduovoj failu;
  `/dcc send nick` bez faila vaicoj, kuru, i pyrmuok pīduovoj failu zam paneļa kursora.
- `/dcc chat nick` voi pīduovuota i pījimta tērzeišona attaisa šķierkli ar nūsaukumu `=nick`, kur īraksteitais īt
  taišni pi ūtra.
- *Puorsyuteišonys* ruoda kotru puorsyuteišonu: sajimtu (`<-`) voi nūsyuteitu (`->`), cik daudz nu juos, cik dreiži
  voi kai jei beidzēs. `Del` atsauc tū, kas zam kursora.

Aiz maršrutētuoja ūtram klientam juosasnīdz itys: īstotit *DCC porti* (`5000-5010`) i puorsyutit jūs iz itū
datoru, i *DCC adrese* -- iz adresi, kū redz uorā.

## Īstatejumi

*Īstatejumi > Īstatejumi > IRC klients* satur nūklusātū *Segvuords* i *Eistais vuords*, *Izīšonys ziņuojums*,
*Izceļšonys vuordi* (atdaleitus ar komatu), kai ruodeit kotrys rindys laiku (*Laika formats*, kai `%H:%M`; tukšs --
naruodeit), cik rindu globoj kotra šķierkle, i slēdžus: *Ruodeit mIRC kruosys*, *Zvons pi izceļšonys*, *Paziņuot pi
izceļšonys*, *Žurnals kotrai šķierklei* i *Savīnuot palaižūt*; i DCC *Lejupīluožu direktoreja*, *DCC porti* i *DCC
adrese*.
