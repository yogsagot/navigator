# IRC klients

![IRC tīkla logs: cilne tā statusam, katram kanālam un katrai privātai sarunai, kanāla rindas ar tā dalībniekiem blakus un rinda, kurā rakstīt](shots/irc-channel.svg)

IRC klients runā IRC tāpat kā mIRC: logs katram tīklam, ar cilni tīkla statusam un pa vienai katram kanālam un
katrai privātai sarunai. Kanāla dalībnieki ir uzskaitīti blakus tā rindām, un tas, kas ierakstīts rindā apakšā,
tiek pateikts redzamajā cilnē vai izpildīts, ja tā ir `/command`. *Rīki > Spraudņi > IRC klients* satur:

| Vienums | Ko tas dara |
|---|---|
| *Pieslēgties...* | Saglabāts tīkls vai ierakstīts serveris (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) un segvārds, ko ņemt |
| *Tīkli...* | Saglabātie tīkli: to serveri, segvārdi, paroles un kanāli, kuriem tie pievienojas |
| *Pārsūtīšanas* | Ar DCC saņemtie un nosūtītie faili, cik tālu katrs ir vai kā tas beidzās |

Jau atvērts tīkls tiek pacelts priekšplānā, nevis atvērts vēlreiz. Serveris, kas ierakstīts bez porta, tiek
sasniegts ar TLS portā 6697; `+` pirms porta pieprasa TLS tajā, un portos 6697 un 7000 tas ir vienmēr.

## IRC logs

Cilnes ir augšējā rindā: vispirms tīkla statuss, tad kanāli un privātās sarunas tādā secībā, kādā tās atvērās.
Cilne, kurā ir kas jauns, ir atzīmēta; kanāls, kurā klients vairs neatrodas, ir parādīts iekavās. Rinda zem cilnēm
ir kanāla tēma, bet statusā -- serveris un tā aizture.

| Taustiņš | Ko tas dara |
|---|---|
| `Enter` | Pasaka ierakstīto vai izpilda `/command` |
| `Up`, `Down` | Kas šajā cilnē ierakstīts iepriekš |
| `Tab` | Pabeidz vārdu pirms kursora: segvārdu (pēdējie runājušie vispirms; rindas sākumā ar `: ` aiz tā), `#channel` vai `/command`. Vēlreiz `Tab` piedāvā nākamo |
| `PgUp`, `PgDn` | Ritina rindas; kad ritināts augšup, tas, kas pienāk, tiek skaitīts apakšējā labajā stūrī |
| `Ctrl+End` | Atpakaļ uz jaunāko rindu |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Nākamā cilne, iepriekšējā |
| `Alt+1`...`Alt+9` | Cilne ar šo numuru |
| `Ctrl+W` | Aizver cilni: kanāls tiek pamests, privātā saruna aizmirsta; statusā tiek aizvērts logs |

Katra cilne patur to, kas tajā bija pusē ierakstīts. Loga izvēlnē *IRC* ir *Pievienoties...*, *Atvērt privātu
sarunu...*, *Segvārds...*, *Prom*, *Kanālu saraksts*, cilnes, *Runāt ar segvārdu* un *Whois segvārdam* segvārdam
zem saraksta kursora, *Pieslēgties vēlreiz*, *Atvienot* un *Aizvērt*; `Enter` uz segvārda sarakstā atver privātu
sarunu ar to. Pieslēgta loga aizvēršana vispirms pajautā, tad pamet tīklu ar iziešanas ziņu.

Rinda, kas nesākas ar `/`, tiek pateikta cilnei. Šīs komandas ir paša klienta; jebkura cita tiek nosūtīta serverim
tāda, kā ierakstīta (`/knock #channel` ir `KNOCK #channel`), un `//text` pasaka tekstu kopā ar slīpsvītru.

| Komanda | Ko tā dara |
|---|---|
| `/join #channel [key]` | Pievienojas kanālam (`#` var izlaist); vairākiem -- ar komatiem |
| `/part [#channel] [reason]` | Pamet kanālu |
| `/msg nick text`, `/query nick [text]` | Pasaka kaut ko privāti; `/query` atver tās cilni |
| `/me text` | Darbība: *\* me māj* |
| `/notice target text`, `/ctcp nick command` | Paziņojums, CTCP vaicājums (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Maina segvārdu |
| `/topic [text]` | Parāda vai iestata kanāla tēmu |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Izmet, aizliedz (segvārds kļūst par `nick!*@*`), abi |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Piešķir vai atņem `@` un `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Režīmi; ielūgums |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kas kāds ir; kas ir kanālā; servera kanāli |
| `/away [text]`, `/back` | Prom ar ziņu, un atpakaļ |
| `/dcc send nick [file]`, `/dcc chat nick` | Nosūta failu, piedāvā tērzēšanu (sk. *DCC* zemāk) |
| `/clear`, `/close` | Iztukšo cilni (šeit, ne tās žurnālu); aizver to |
| `/quit [reason]` | Pamet tīklu; logs paliek |
| `/raw line` | Nosūta rindu serverim tādu, kāda tā ir |

Treknrakstu un krāsas, ko sūta citi, rāda tāpat kā mIRC (uzstādījums *Rādīt mIRC krāsas* tos izslēdz). Lai tos
sūtītu, rakstiet `%B` treknrakstam, `%C` un krāsas numuru krāsai (`%C4red`), `%I` slīprakstam, `%U` pasvītrojumam,
`%R` inversijai, `%O`, lai tos visus beigtu, un `%%` procentu zīmei: `Ctrl+B` un `Ctrl+K` ir paša Navigator taustiņi.

Rinda, kurā minēts segvārds vai kāds no *Izcelšanas vārdi*, ir izcelta: tā tiek attiecīgi iekrāsota, tās cilne
atzīmēta, atskan termināļa zvans, un, kamēr terminālis nav priekšplānā, par to paziņo darbvirsmas paziņojums.
Privāta ziņa arī skaitās izcelta.

## Tīkli

*Tīkli...* uzskaita saglabātos tīklus, kas glabājas failā `networks.toml` spraudņa datu direktorijā
(`~/.local/share/navigator/plugin-data/irc/`). *Pievienot...* un *Rediģēt...* atver vienu tīklu:

- *Serveri*: tiek mēģināti pēc kārtas, atdalīti ar komatu, rakstīti tāpat, kā tos pieņem *Pieslēgties...*.
- *Segvārds* un *Rezerves segvārdi*: ņemtais segvārds un tie, ko mēģina, ja tas ir aizņemts (pēc tam segvārds ar
  pievienotu `_`). Ja tukšs, segvārds ir no uzstādījuma *Segvārds*.
- *Lietotājvārds*, *Īstais vārds*: tas, ko rāda `WHOIS`.
- *SASL*: pieteikšanās tīkla servisos pirms pievienošanās jebkam -- *PLAIN* ar *Konts* (citādi segvārdu) un tā
  paroli, vai *EXTERNAL* ar klienta *Sertifikāts* (PEM fails ar tā atslēgu, ko uzrāda arī TLS).
- *Servera parole*, *SASL parole* un *NickServ parole*: glabājas darbvirsmas atslēgu glabātuvē, nekad failā. Bez
  atslēgu glabātuves nekas netiek glabāts, un SASL un NickServ paroles tiek prasītas, kad tīklam pieslēdzas.
- *Pievienoties uzreiz*: kanāli, kuriem pievienoties pēc pieslēgšanās, atdalīti ar komatu; `#channel key` kanālam
  ar atslēgu.
- *Komandas*: tiek ierakstītas pēc pieslēgšanās, pirms pievienošanās: `/mode me +x; /msg HostServ ON`, atdalītas ar
  `;`.
- *Identificēties NickServ*: pēc pieslēgšanās NickServ tiek nosūtīts `IDENTIFY` -- tīklam bez SASL.
- *Pieslēgties startējot*: tīklam pieslēdzas, kad Navigator startē (ja ieslēgts uzstādījums *Pieslēgties
  startējot*).

Savienojums, kas pārtrūkst, tiek izveidots vēlreiz pēc gaidīšanas, kas ar katru reizi kļūst garāka, un kanāliem,
kuriem bija pievienojies, pievienojas atkal. Serverim, kas klusē divas minūtes, pajautā, vai tas ir tur; ja tas
klusē vēl divas minūtes, to pamet un pieslēdzas atkal. Tas, kas tiek sūtīts, iet servera tempā, tāpēc garu
ielīmējumu neuzskata par plūdināšanu.

*Iestatījumi > Saglabāt darbvirsmu* patur katra tīkla logu un tā cilnes: ielādējot darbvirsmu, tiek pieslēgts atkal
un pievienots kanāliem atkal.

## Žurnāli

Katras cilnes rindas tiek rakstītas failā `logs/NETWORK/TAB/YYYY-MM-DD.log` spraudņa datu direktorijā kā vienkāršs
teksts, pa rindai -- `12:00:05 <ada> morning all` --, ko parāda `F3`. Kad cilne atveras atkal, tās pēdējās rindas
tiek nolasītas atpakaļ no tās žurnāliem, virs rindas *Rindas no žurnāla*. *Žurnāls katrai cilnei* izslēdz žurnālus.

## DCC

DCC sūta failus un tērzēšanas tieši starp diviem klientiem, bez servera.

- Par piedāvātu failu tiek pajautāts, norādot tā nosaukumu un izmēru. Pieņemts, tas nonāk direktorijā
  *Lejupielāžu direktorija* -- citādi darbvirsmas lejupielāžu direktorijā, citādi `downloads` spraudņa datu
  direktorijā --, ar citu nosaukumu, ja tāds jau ir; ja tur jau ir īsāks fails ar tādu nosaukumu, tiek prasīts tā
  atlikums.
- `/dcc send nick file` vai *Sūtīt ar IRC DCC...* paneļa faila labā klikšķa izvēlnē piedāvā failu; `/dcc send nick`
  bez faila pajautā, kuru, un vispirms piedāvā failu zem paneļa kursora.
- `/dcc chat nick` vai piedāvāta un pieņemta tērzēšana atver cilni ar nosaukumu `=nick`, kur ierakstītais iet tieši
  pie otra.
- *Pārsūtīšanas* uzskaita katru pārsūtīšanu: saņemta (`<-`) vai nosūtīta (`->`), cik daudz no tās, cik ātri vai kā
  tā beidzās. `Del` atceļ to, kas zem kursora.

Aiz maršrutētāja otram klientam jāsasniedz šis: iestatiet *DCC porti* (`5000-5010`) un pārsūtiet tos uz šo datoru,
un *DCC adrese* -- uz adresi, ko redz ārpusē.

## Uzstādījumi

*Iestatījumi > Uzstādījumi > IRC klients* satur noklusēto *Segvārds* un *Īstais vārds*, *Iziešanas ziņa*,
*Izcelšanas vārdi* (atdalītus ar komatu), kā rādīt katras rindas laiku (*Laika formāts*, kā `%H:%M`; tukšs -- nerādīt),
cik rindu glabā katra cilne, un slēdžus: *Rādīt mIRC krāsas*, *Zvans izcelšanas brīdī*, *Paziņot izcelšanas brīdī*,
*Žurnāls katrai cilnei* un *Pieslēgties startējot*; kā arī DCC *Lejupielāžu direktorija*, *DCC porti* un *DCC
adrese*.
