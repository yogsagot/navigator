# IRC müşderi

![IRC toruň penjiresi: onuň ýagdaýy, her kanal we her şahsy söhbet üçin bir bölüm, kanalyň setirleri we olaryň gapdalynda agzalary, we ýazylýan setir](shots/irc-channel.svg)

IRC müşderi IRC-de mIRC ýaly gürleşýär: her tor üçin bir penjire, onda toruň ýagdaýynyň bölümi we her kanal hem-de her
şahsy söhbet (*query*) üçin bir bölüm bar. Kanalyň agzalary onuň setirleriniň gapdalynda sanalýar, aşaky setirde
ýazylan zat bolsa görkezilen bölümde aýdylýar, ýa-da ol `/command` bolsa, ýerine ýetirilýär.
*Gurallar > Plaginler > IRC müşderi* içinde:

| Bölüm | Näme edýär |
|---|---|
| *Birikmek...* | Saklanan tor, ýa-da ýazylan serwer (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) we alynjak lakam |
| *Torlar...* | Saklanan torlar: olaryň serwerleri, lakamlary, parollary we goşulýan kanallary |
| *Geçirişler* | DCC bilen alnan we iberilen faýllar, her biriniň näçe ýöräni ýa-da nähili gutarany |

Eýýäm açyk tor täzeden açylmaýar, öňe çykarylýar. Portsyz ýazylan serwere 6697-de TLS bilen birikilýär; portdan öňki
`+` şol portda TLS soraýar, 6697 we 7000-de bolsa TLS hemişe bar.

## IRC penjiresi

Bölümler iň ýokarky setirde: ilki toruň ýagdaýy, soňra kanallar we şahsy söhbetler açylan tertibinde. Täze zady bolan
bölüm bellenýär; müşderiniň indi içinde däl kanaly ýaýyň içinde görkezilýär. Bölümleriň aşagyndaky setir kanalyň
temasydyr, ýagdaýda bolsa serwer we onuň gijikmesi.

| Düwme | Näme edýär |
|---|---|
| `Enter` | Ýazylany aýtmak, ýa-da `/command` ýerine ýetirmek |
| `Up`, `Down` | Bu bölümde öň ýazylanlar |
| `Tab` | Kursoryň öňündäki sözi doldurmak: lakam (soňky gürlänler birinji; setiriň başynda yzyndan `: `), `#channel` ýa-da `/command`. Ýene `Tab` indikisini hödürleýär |
| `PgUp`, `PgDn` | Setirleri aýlamak; ýokary aýlanan wagty gelenler aşaky sag burçda sanalýar |
| `Ctrl+End` | Iň täze setire gaýtmak |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Indiki bölüm, öňki bölüm |
| `Alt+1`...`Alt+9` | Şol belgili bölüm |
| `Ctrl+W` | Bölümi ýapmak: kanaldan çykylýar, şahsy söhbet ýatdan çykarylýar; ýagdaýda penjire ýapylýar |

Her bölüm özünde ýarym ýazylan zady saklaýar. Penjiräniň *IRC* menýusynda *Goşulmak...*, *Şahsy söhbet açmak...*,
*Lakam...*, *Daşarda*, *Kanallaryň sanawy*, bölümler, sanawyň kursorynyň aşagyndaky lakam üçin *Lakam bilen söhbet* we
*Lakamyň Whois*, *Täzeden birikmek*, *Aýyrmak* we *Ýapmak* bar; sanawdaky lakamda `Enter` onuň bilen şahsy söhbet açýar.
Birikdirilen penjiräni ýapmazdan öň soralýar, soňra çykyş habary bilen tordan çykylýar.

`/` bilen başlanmaýan setir bölümde aýdylýar. Bu buýruklar müşderiniň özüniňki; başga islendik buýruk serwere ýazylyşy
ýaly iberilýär (`/knock #channel` — bu `KNOCK #channel`), `//text` bolsa teksti ýapgyt çyzygy bilen bilelikde aýdýar.

| Buýruk | Näme edýär |
|---|---|
| `/join #channel [key]` | Kanala goşulmak (`#` taşlanyp bilner); birnäçesi otur bilen |
| `/part [#channel] [reason]` | Kanaldan çykmak |
| `/msg nick text`, `/query nick [text]` | Bir zady şahsy aýtmak; `/query` onuň bölümini açýar |
| `/me text` | Hereket: *\* me el bulaýar* |
| `/notice target text`, `/ctcp nick command` | Bildiriş, CTCP soragy (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Lakamy üýtgetmek |
| `/topic [text]` | Kanalyň temasyny görkezmek ýa-da bellemek |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Kowmak, gadagan etmek (lakam `nick!*@*` edilýär), ikisi hem |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | `@` we `+` bermek ýa-da almak |
| `/mode [target] modes`, `/invite nick [#channel]` | Režimler; çakylyk |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kimiň kimdigi; kanalda kimiň bardygy; serweriň kanallary |
| `/away [text]`, `/back` | Habar bilen daşarda, we gaýdyp gelmek |
| `/dcc send nick [file]`, `/dcc chat nick` | Faýl ibermek, söhbet hödürlemek (aşakdaky *DCC* serediň) |
| `/clear`, `/close` | Bölümi arassalamak (şu ýerde, žurnalyny däl); ony ýapmak |
| `/quit [reason]` | Tordan çykmak; penjire galýar |
| `/raw line` | Serwere setiri bolşy ýaly ibermek |

Başgalaryň iberen galyň ýazgysy we reňkleri mIRC görkezişi ýaly görkezilýär (*mIRC reňklerini görkezmek* sazlamasy
olary öçürýär). Olary ibermek üçin galyň üçin `%B`, reňk üçin `%C` we reňkiň belgisini (`%C4red`), kursiw üçin `%I`,
aşagyny çyzmak üçin `%U`, ters reňk üçin `%R`, hemmesini gutarmak üçin `%O`, göterim belgisi üçin `%%` ýazyň: `Ctrl+B`
we `Ctrl+K` Navigator-yň öz düwmeleri.

Lakamy ýa-da *Bellik sözleri*-niň birini agzaýan setir bellikdir: ol şeýle reňklenýär, bölümi bellenýär, terminalyň
zeňi kakylýar, terminal öňde däl wagty bolsa iş stolunyň habarnamasy muny aýdýar. Şahsy habar hem bellik hasaplanýar.

## Torlar

*Torlar...* saklanan torlary sanaýar, olar plaginiň maglumat bukjasyndaky
(`~/.local/share/navigator/plugin-data/irc/`) `networks.toml`-da saklanýar. *Goşmak...* we *Üýtgetmek...* bir tory
açýar:

- *Serwerler*: nobatma-nobat synanyşylýar, aralarynda otur, *Birikmek...* kabul edişi ýaly ýazylýar.
- *Lakam* we *Ätiýaçlyk lakamlar*: alynýan lakam, we ol eýýäm alnan bolsa synanyşylýanlar (soňra lakama `_` goşulýar).
  Boş goýulsa, lakam *Lakam* sazlamasyndaky bolýar.
- *Ulanyjy ady*, *Hakyky ady*: `WHOIS`-iň görkezýän zady.
- *SASL*: bir zada goşulmazdan öň toruň hyzmatlaryna girmek -- *PLAIN* *Hasap* (bolmasa lakam) we onuň paroly bilen,
  ýa-da *EXTERNAL* müşderiniň *Sertifikat*-y bilen (açary bilen bilelikde PEM faýly, ony TLS hem hödürleýär).
- *Serwer*, *SASL* we *NickServ* parollary: iş stolunyň açar ammarynda saklanýar, hiç haçan faýlda däl. Açar ammary
  bolmasa, hiç zat saklanmaýar, SASL we NickServ parollary bolsa tora birikilende soralýar.
- *Awtomatik goşulmak*: birikilenden soň goşulýan kanallar, aralarynda otur; açarly kanal üçin `#channel key`.
- *Buýruklar*: birikilenden soň, goşulmazdan öň ýazylýar: `/mode me +x; /msg HostServ ON`, aralarynda `;`.
- *NickServ-de tanalmak*: birikilenden soň NickServ-e `IDENTIFY` iberilýär, SASL-siz tor üçin.
- *Işe başlanda birikmek*: Navigator işe başlanda birikilýär (*Işe başlanda birikmek* sazlamasy açyk bolsa).

Üzülen birikme täzeden gurulýar, her gezek uzalýan garaşmadan soň, goşulan kanallara bolsa täzeden goşulýar. Iki minut
dymýan serwerden onuň barlygy soralýar; ýene iki minut dymsa, ondan çykylyp, täzeden birikilýär. Iberilýän zat serweriň
depgininde gidýär, şonuň üçin uzyn goýlan tekst flud hasaplanmaýar.

*Parametrler > Iş stoluny ýazmak* her toruň penjiresini we bölümlerini saklaýar: iş stoluny ýüklemek täzeden birikýär we
kanallara täzeden goşulýar.

## Žurnallar

Her bölümiň setirleri plaginiň maglumat bukjasyndaky `logs/NETWORK/TAB/YYYY-MM-DD.log`-a ýönekeý tekst hökmünde, her
setir aýratyn ýazylýar -- `12:00:05 <ada> morning all` --, ony `F3` görkezýär. Bölüm täzeden açylanda, onuň soňky
setirleri žurnallaryndan täzeden okalýar, *Žurnaldan setirler* setiriniň üstünde. *Her bölümiň žurnaly* žurnallary
öçürýär.

## DCC

DCC faýllary we söhbetleri iki müşderiniň arasynda göni, serwersiz iberýär.

- Hödürlenen faýl hakynda onuň ady we ölçegi bilen soralýar. Kabul edilse, ol *Ýükleme bukjasy*-na düşýär -- bolmasa iş
  stolunyň ýükleme bukjasyna, bolmasa plaginiň maglumat bukjasyndaky `downloads`-a --, şol atly faýl eýýäm bar bolsa,
  öz ady bilen; şol atly gysgarak faýl bar bolsa, onuň galan bölegi soralýar.
- `/dcc send nick file`, ýa-da paneliň sag düwme menýusynda faýlda *IRC DCC bilen ibermek...*, faýl hödürleýär; ýeke
  `/dcc send nick` haýsysyny diýip soraýar, ilki paneliň kursorynyň aşagyndaky faýly hödürläp.
- `/dcc chat nick`, ýa-da hödürlenen we kabul edilen söhbet, `=nick` atly bölüm açýar, şol ýerde ýazylanlar göni oňa
  gidýär.
- *Geçirişler* her geçirişi sanaýar: alnan (`<-`) ýa-da iberilen (`->`), onuň näçesi, näçe çalt, ýa-da nähili gutarany.
  `Del` kursoryň aşagyndakyny ýatyrýar.

Router-iň aňyrsynda bolsa, beýleki müşderi bu müşderä ýetmeli: *DCC portlary* (`5000-5010`) sazlaň we olary şu
kompýutere ugrukdyryň, *DCC salgysy*-na bolsa daşyndan görünýän salgyny ýazyň.

## Sazlamalar

*Parametrler > Sazlamalar > IRC müşderi* içinde deslapky *Lakam* we *Hakyky ady*, *Çykyş habary*, *Bellik sözleri*
(aralarynda otur), her setiriň wagtynyň nähili görkezilýändigi (*Wagt formaty*, mysal üçin `%H:%M`; görkezmezlik üçin
boş), her bölümiň näçe setir saklaýandygy, we açarlar bar: *mIRC reňklerini görkezmek*, *Bellikde zeň*, *Bellikde habar
bermek*, *Her bölümiň žurnaly* we *Işe başlanda birikmek*; hem-de DCC-iň *Ýükleme bukjasy*, *DCC portlary* we *DCC
salgysy*.
