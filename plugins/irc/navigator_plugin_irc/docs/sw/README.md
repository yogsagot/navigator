# Mteja wa IRC

![Dirisha la mtandao wa IRC: kichupo cha hali yake, cha kila chaneli na cha kila mazungumzo ya faragha, mistari ya chaneli na wanachama wake kando yake, na mstari wa kuandika](shots/irc-channel.svg)

Mteja wa IRC huongea kwenye IRC kama mIRC: dirisha moja kwa kila mtandao, lenye kichupo cha hali ya mtandao na kimoja
kwa kila chaneli na kila mazungumzo ya faragha (*query*). Wanachama wa chaneli huorodheshwa kando ya mistari yake, na
kinachoandikwa kwenye mstari wa chini husemwa katika kichupo kinachoonyeshwa, au hutekelezwa kikiwa ni `/command`.
*Vifaa > Programu-jalizi > Mteja wa IRC* ina:

| Kipengee | Kinachofanya |
|---|---|
| *Unganisha...* | Mtandao uliohifadhiwa, au seva iliyoandikwa (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) pamoja na lakabu ya kuchukua |
| *Mitandao...* | Mitandao iliyohifadhiwa: seva zake, lakabu, manenosiri na chaneli inazojiunga nazo |
| *Hamisho* | Faili zilizopokelewa na kutumwa kwa DCC, kila moja imefika wapi au iliishaje |

Mtandao ulio wazi tayari haufunguliwi tena, huletwa mbele. Seva iliyoandikwa bila poti hufikiwa kwa TLS kwenye 6697;
`+` kabla ya poti huomba TLS kwenye poti hiyo, na 6697 na 7000 huwa na TLS daima.

## Dirisha la IRC

Vichupo viko kwenye mstari wa juu: hali ya mtandao kwanza, kisha chaneli na mazungumzo ya faragha kwa mpangilio
yalivyofunguliwa. Kichupo chenye kitu kipya huwekwa alama; chaneli ambayo mteja hayumo tena huonyeshwa ndani ya mabano.
Mstari ulio chini ya vichupo ni mada ya chaneli, au, katika hali, seva na ucheleweshaji wake.

| Kitufe | Kinachofanya |
|---|---|
| `Enter` | Sema kilichoandikwa, au tekeleza `/command` |
| `Up`, `Down` | Kilichoandikwa kabla katika kichupo hiki |
| `Tab` | Kamilisha neno lililo kabla ya kishale: lakabu (waliozungumza mwisho kwanza; mwanzoni mwa mstari ikifuatwa na `: `), `#channel` au `/command`. `Tab` tena hutoa inayofuata |
| `PgUp`, `PgDn` | Sogeza mistari; ikiwa imesogezwa juu, kinachofika huhesabiwa chini kulia |
| `Ctrl+End` | Rudi kwenye mstari mpya zaidi |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Kichupo kifuatacho, kile cha nyuma |
| `Alt+1`...`Alt+9` | Kichupo cha nambari hiyo |
| `Ctrl+W` | Funga kichupo: chaneli huachwa, mazungumzo ya faragha husahauliwa; kwenye hali, dirisha hufungwa |

Kila kichupo hukumbuka kilichoandikwa nusu ndani yake. Menyu ya *IRC* ya dirisha ina *Jiunge...*, *Fungua mazungumzo...*,
*Lakabu...*, *Sipo*, *Orodha ya chaneli*, vichupo, *Ongea na lakabu* na *Whois ya lakabu* kwa lakabu iliyo chini ya
kishale cha orodha, *Unganisha tena*, *Tenganisha* na *Funga*; `Enter` kwenye lakabu katika orodha hufungua mazungumzo ya
faragha naye. Kufunga dirisha lililounganishwa huuliza kwanza, kisha huacha mtandao kwa ujumbe wa kutoka.

Mstari usioanza na `/` husemwa kwenye kichupo. Amri hizi ni za mteja mwenyewe; nyingine yoyote hutumwa kwa seva jinsi
ilivyoandikwa (`/knock #channel` ni `KNOCK #channel`), na `//text` husema maandishi, pamoja na mkwaju.

| Amri | Kinachofanya |
|---|---|
| `/join #channel [key]` | Jiunge na chaneli (`#` inaweza kuachwa); kadhaa kwa koma |
| `/part [#channel] [reason]` | Ondoka kwenye chaneli |
| `/msg nick text`, `/query nick [text]` | Sema kitu kwa faragha; `/query` hufungua kichupo chake |
| `/me text` | Kitendo: *\* me anapunga mkono* |
| `/notice target text`, `/ctcp nick command` | Ilani, ombi la CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Badilisha lakabu |
| `/topic [text]` | Onyesha au weka mada ya chaneli |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Fukuza, piga marufuku (lakabu hufanywa `nick!*@*`), vyote viwili |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Toa au ondoa `@` na `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Hali za modi; mwaliko |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Mtu ni nani; nani yumo kwenye chaneli; chaneli za seva |
| `/away [text]`, `/back` | Sipo pamoja na ujumbe, na kurudi |
| `/dcc send nick [file]`, `/dcc chat nick` | Faili inatumwa, gumzo linatolewa (tazama *DCC* hapa chini) |
| `/clear`, `/close` | Safisha kichupo (hapa, si kumbukumbu yake); kifunge |
| `/quit [reason]` | Ondoka kwenye mtandao; dirisha hubaki |
| `/raw line` | Tuma mstari kwa seva jinsi ulivyo |

Herufi nzito na rangi zinazotumwa na wengine huonyeshwa kama mIRC inavyozionyesha (mpangilio wa *Onyesha rangi za mIRC*
huzizima). Ili kuzituma, andika `%B` kwa herufi nzito, `%C` na nambari ya rangi kwa rangi (`%C4red`), `%I` kwa italiki,
`%U` kwa mstari chini, `%R` kwa rangi zilizogeuzwa, `%O` kuzimaliza zote, na `%%` kwa alama ya asilimia: `Ctrl+B` na
`Ctrl+K` ni vitufe vya Navigator yenyewe.

Mstari unaotaja lakabu, au mojawapo ya *Maneno ya kuangazia*, ni uangaziaji: hupakwa rangi hivyo, kichupo chake huwekwa
alama, kengele ya terminal hulia, na terminal isipokuwa mbele, arifa ya eneo-kazi huieleza. Ujumbe wa faragha huhesabiwa
kuwa uangaziaji pia.

## Mitandao

*Mitandao...* huorodhesha mitandao iliyohifadhiwa, katika `networks.toml` kwenye folda ya data ya programu-jalizi
(`~/.local/share/navigator/plugin-data/irc/`). *Ongeza...* na *Hariri...* hufungua mtandao mmoja:

- *Seva*: hujaribiwa kwa zamu, koma kati yake, zimeandikwa jinsi *Unganisha...* inavyozipokea.
- *Lakabu* na *Lakabu za akiba*: lakabu inayochukuliwa, na zile zinazojaribiwa ikiwa imeshachukuliwa (kisha lakabu
  ikiongezwa `_`). Ikiachwa tupu, lakabu ni ile ya mpangilio wa *Lakabu*.
- *Jina la mtumiaji*, *Jina halisi*: kile ambacho `WHOIS` huonyesha.
- *SASL*: kuingia kwenye huduma za mtandao kabla ya kujiunga na chochote -- *PLAIN* kwa *Akaunti* (au sivyo lakabu) na
  nenosiri lake, au *EXTERNAL* kwa *Cheti* cha mteja (faili ya PEM pamoja na ufunguo wake, ambayo TLS huiwasilisha pia).
- Manenosiri ya *Seva*, *SASL* na *NickServ*: huhifadhiwa kwenye mnyororo wa funguo wa eneo-kazi, kamwe si kwenye faili.
  Bila mnyororo wa funguo hakuna kinachohifadhiwa, na manenosiri ya SASL na NickServ huulizwa mtandao unapounganishwa.
- *Jiunge kiotomatiki*: chaneli zinazojiungwa baada ya kuunganishwa, koma kati yake; `#channel key` kwa chaneli yenye
  ufunguo.
- *Amri*: huandikwa baada ya kuunganishwa, kabla ya kujiunga: `/mode me +x; /msg HostServ ON`, `;` kati yake.
- *Jitambulishe kwa NickServ*: `IDENTIFY` hutumwa kwa NickServ baada ya kuunganishwa, kwa mtandao usio na SASL.
- *Unganisha mwanzoni*: huunganishwa Navigator inapoanza (mpangilio wa *Unganisha mwanzoni* ukiwa umewashwa).

Muunganisho unaokatika hufanywa tena, baada ya kusubiri kunakoongezeka kila mara, na chaneli zilizokuwa zimejiungwa
hujiungwa tena. Seva iliyonyamaza kwa dakika mbili huulizwa kama ipo; ikinyamaza dakika mbili zaidi, huachwa na
kuunganishwa tena. Kinachotumwa huenda kwa kasi ya seva, ili ubandikaji mrefu usichukuliwe kuwa mafuriko.

*Chaguo > Hifadhi eneo-kazi* huhifadhi dirisha la kila mtandao na vichupo vyake: kupakia eneo-kazi huunganisha tena na
kujiunga na chaneli tena.

## Kumbukumbu

Mistari ya kila kichupo huandikwa kwenye `logs/NETWORK/TAB/YYYY-MM-DD.log` katika folda ya data ya programu-jalizi,
kama maandishi matupu, mstari mmoja mmoja -- `12:00:05 <ada> morning all` -- ambayo `F3` huonyesha. Kichupo
kinapofunguliwa tena, mistari yake ya mwisho husomwa tena kutoka kwenye kumbukumbu zake, juu ya mstari wa *Mistari
kutoka kwenye kumbukumbu*. *Kumbukumbu ya kila kichupo* huzima kumbukumbu.

## DCC

DCC hutuma faili, na gumzo, moja kwa moja kati ya wateja wawili, bila seva.

- Faili inayotolewa huulizwa, pamoja na jina na ukubwa wake. Ikikubaliwa, huenda kwenye *Folda ya vipakuliwa* -- au
  sivyo folda ya vipakuliwa ya eneo-kazi, au sivyo `downloads` katika folda ya data ya programu-jalizi --, kwa jina lake
  yenyewe ikiwa kuna faili ya jina hilo tayari; ikiwa faili fupi zaidi ya jina hilo ipo, sehemu iliyobaki huombwa.
- `/dcc send nick file`, au *Tuma kwa IRC DCC...* kwenye faili katika menyu ya kubofya kulia ya paneli, hutoa faili;
  `/dcc send nick` peke yake huuliza ipi, ikitoa kwanza faili iliyo chini ya kishale cha paneli.
- `/dcc chat nick`, au gumzo lililotolewa na kukubaliwa, hufungua kichupo kiitwacho `=nick`, ambapo kinachoandikwa
  huenda moja kwa moja kwao.
- *Hamisho* huorodhesha kila uhamisho: uliopokelewa (`<-`) au uliotumwa (`->`), kiasi chake, kasi yake, au jinsi
  ulivyoisha. `Del` hughairi ule ulio chini ya kishale.

Nyuma ya kipanga njia, mteja mwingine lazima amfikie huyu: weka *Poti za DCC* (`5000-5010`) na uzielekeze kwa kompyuta
hii, na *Anwani ya DCC* kwa anwani ambayo nje huiona.

## Mipangilio

*Chaguo > Mipangilio > Mteja wa IRC* ina *Lakabu* na *Jina halisi* chaguo-msingi, *Ujumbe wa kutoka*, *Maneno ya
kuangazia* (koma kati yake), jinsi saa ya kila mstari inavyoonyeshwa (*Muundo wa saa*, kama `%H:%M`; tupu kwa kutokuwa
nayo), mistari mingapi kila kichupo huhifadhi, na swichi: *Onyesha rangi za mIRC*, *Kengele ikiangaziwa*, *Arifu
ikiangaziwa*, *Kumbukumbu ya kila kichupo* na *Unganisha mwanzoni*; na za DCC *Folda ya vipakuliwa*, *Poti za DCC* na
*Anwani ya DCC*.
