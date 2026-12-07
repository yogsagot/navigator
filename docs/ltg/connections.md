# Savīnuojumi

Kai paneli uzlikt iz serveri i kai tiek globuoti savīnuojumi, kurus lītojat. Kas ir kotrs vītys vaids i cytys vītu
sasnīgšonys vīsys ir lopā [Vītys cytur nakai diskā](drives.md).

## Savīnuojumu pōrvaldnīks

Kotrs *Reiki > Savīnuojumi* īraksts, kai *SSH (SFTP)* (`Alt+F11`), atver kreisajā pusē tuo protokola paturātūs savīnuojumus,
a lobajā pusē vīna savīnuojuma rindys.

![SSH savīnuojuma lūgs: treis saglobuotī savīnuojumi kreisajā pusē, pyrmuo vuords, serveris, lītuotuojs, ports i direktoreja lobajā](shots/link-manager.svg)

- Lūgs atveras ar tukšom rindom. Aizpiļdit jūs i spīdit *Savīnuot* savīnuojumam, kuru napatur.
- Izavielejit savīnuojumu zam *Saglobuotī*, lai īlikt jū rindās. Dubuļklikšķs savīnoj ar tū.
- *Jauns* izveidoj paturātū savīnuojumu ar vuordu, kuru var puorrakstīt. *Saglobuot* patur tū, kū mainējit; mainīts
  savīnuojums tiek atzeimōts ar `*`, i aizejūt vaicoj, voi saglobuot. *Dzēst* nūjam savīnuojumu.
- *Savīnuot* syuta aktivū paneli turp. No *Reiki > Attuoluo čaula* tuo vītā atver čaulu lūgā.

Rindys ir [savīnuojuma](#savīnuojums) rindys. Kotra atceras, kū tymā bejs iepreikš; `Down` iz rindys atver juos vāsturi.

SSH pōrvaldnīkam ir vēļ treis:

- *ssh parametri* tiek dūti `ssh`, kod tiek atvārta attuoluo čaula.
- *Puorsyuteišona* nūsoka savīnuojuma [portu puorsyuteišonu](#portu-puorsyuteišona).
- *Kopēt atslāgu* īlīk vīnu nu jiusu publiskajom atslāgom iz serveri, tai ka vēļuokī savīnuojumi paroli navaicoj.

rclone pōrvaldnīka *Konfigurēt* palaiž `rclone config`, lai īstateitu attuolinūs.

## Savīnuojums

![SSH savīnuojuma lūgs aizpiļdeits: serveris, lītuotuojs, ports, direktoreja i vuords, i Paturēt savīnuojumu sarokstā](shots/connect.svg)

| Rinda | Kas tys ir |
|---|---|
| *Serveris* | Servera vuords voi adrese. SSH gadejumā der `Host` vuords nu `~/.ssh/config`, i tys, kū fails saka, aizpiļda tukšū lītuotuoju i portu |
| *Lītuotuojs* | Lītuotuojs, ar kuru savīnuotīs |
| *Ports* | Ports, ka tys nav protokola parostais |
| *Direktoreja* | Kur paneļs suok serverī |
| *Vuords* | Vuords, ar kuru savīnuojums tiek paturāts |

Rindys protokolim mozliet atsaškir: FTP savīnuojumam ir *Šifrēt ar TLS*, kas padora jū par FTPS, a GVfs/KIO vītai
ir viņ *Vuords* i *URI*.

*Paturēt savīnuojumu sarokstā* saglobuoj savīnuojumu ar juo vuordu, lai savīnuotu vēļreiz vīnā solī.

## Paroles i paroļu frazes

Servera parole voi privatuos atslāgys paroļu fraze tiek vaicuota, kod savīnuojumam tuo vajag. *Saglobuot atslāgu saiškī*
atceras jū dorbavērsmys atslāgu saiškī, tai ka vairuok navaicoj. Tys ir radzams viņ tī, kur ir atslāgu saiškis, kurā
jū paturēt.

## Nazynoma serveri atslāga

Pyrmū reizi savīnojūtīs ar SSH serveri, juo atslāgys nav `~/.ssh/known_hosts`, i jius vaicoj, voi turpynuot, kai
vaicoj `ssh`.

![Nazynomuo SSH servera vaicuojums: serveris, juo atslāgys tips i nūspīdums, i pogys Pījimt, Saglobuot i Atceļt](shots/host-key.svg)

- *Pījimt* uztic atslāgai viņ itim savīnuojumam.
- *Saglobuot* ari īraksta jū `~/.ssh/known_hosts`, tai ka vairuok navaicoj.
- *Atceļt* nasavīnoj.

Pyrms pījimšonys saleidzynojit ruodeitū nūspīdumu ar tū, kuru sajēmēt nu servera administratora.

## Portu puorsyuteišona

*Puorsyuteišona* SSH pōrvaldnīkā uzskaita savīnuojuma portu puorsyuteišonu. *Pīvīnuot*, *Lobuot* i *Dzēst* maina sarokstu,
kuru patur kūpā ar savīnuojumu, kod saglobuojit.

![Portu puorsyuteišonys lūgs: divi lokali puorsyuteišonys, attuolais i dinamiskais SOCKS, ar Pīvīnuot, Lobuot i Dzēst](shots/port-forwards.svg)

| Vaids | Kū tys dora |
|---|---|
| *Lokals (-L)* | Ports itymā datorā ved iz mierķi, kuru sasnādz nu servera |
| *Attuols (-R)* | Ports serverī ved iz mierķi, kuru sasnādz nu itymā datora |
| *Dinamisks, SOCKS (-D)* | Ports itymā datorā ir SOCKS starpnīks cauri serverim |

*Klausis adrese* i *Klauseišonuos ports* ir golš, kas gaida savīnuojumus, a *Mierķa serveris* i *Mierķa ports* ir tur, kur
tī tiek syuteiti. Dinamiskajai puorsyuteišonai mierķa nav.

## Saglobuotuos saitis

*Reiki > Saglobuotuos saitis* uzskaita vysu protokolu paturātūs savīnuojumus vīnā lūgā. *Savīnuot* atver tū, kas ir zam
kursora, *Lobuot* maina jū, *Pīvīnuot* izveidoj jaunu i *Dzēst* nūjam. Izmaiņys tiek paturātys, kod izīt ar *OK*.

![Saglobuotū saišu lūgs: pīci savīnuojumi iz SFTP, FTP, SMB i S3, kotram ar vuordu, protokolu i serveri](shots/saved-links.svg)

*Reiki > Atvīnuot*, `Alt+H`, aiztaisa savīnuojumu; paneļs, kas jū ruodēja, īt atpakaļ iz disku.
