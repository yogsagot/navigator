# IRC client

![Ang window ng isang IRC network: may tab para sa status nito, para sa bawat channel at bawat pribadong usapan, ang mga linya ng channel na may mga miyembro sa tabi, at ang linyang tinitipan](shots/irc-channel.svg)

Nakikipag-usap ang IRC client sa IRC gaya ng mIRC: isang window para sa bawat network, na may tab para sa status ng network at
isa para sa bawat channel at bawat pribadong usapan (*query*). Nakalista ang mga miyembro ng channel sa tabi ng mga linya nito,
at ang itinipa sa linya sa ibaba ay sinasabi sa tab na nakikita, o isinasagawa kapag ito ay `/command`.
Nasa *Mga Utility > Mga plugin > IRC client* ang:

| Entry | Ano ang ginagawa nito |
|---|---|
| *Kumonekta...* | Isang nakatagong network, o itinipang server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) kasama ang nick na gagamitin |
| *Mga network...* | Ang mga nakatagong network: ang kanilang mga server, nick, password at ang mga channel na sinasalihan nila |
| *Mga transfer* | Ang mga file na natanggap at naipadala sa DCC, kung gaano na kalayo ang bawat isa o kung paano ito natapos |

Ang network na bukas na ay dinadala sa harap sa halip na buksan muli. Ang server na itinipa nang walang port ay inaabot sa TLS sa
6697; ang `+` bago ang port ay humihingi ng TLS doon, at laging may TLS ang 6697 at 7000.

## Ang IRC window

Nasa pinakamataas na linya ang mga tab: una ang status ng network, pagkatapos ang mga channel at pribadong usapan ayon sa
pagkakasunod ng pagbukas. Minamarkahan ang tab na may bago; ang channel na wala na roon ang client ay ipinapakita sa loob ng
panaklong. Ang linya sa ilalim ng mga tab ay ang topic ng channel, o sa status, ang server at ang lag nito.

| Key | Ano ang ginagawa nito |
|---|---|
| `Enter` | Sabihin ang itinipa, o isagawa ang `/command` |
| `Up`, `Down` | Ang itinipa dati sa tab na ito |
| `Tab` | Kumpletuhin ang salita bago ang cursor: isang nick (una ang mga huling nagsalita; sa simula ng linya, sinusundan ng `: `), isang `#channel` o isang `/command`. Ang `Tab` ulit ay nag-aalok ng susunod |
| `PgUp`, `PgDn` | I-scroll ang mga linya; habang naka-scroll pataas, binibilang sa kanang ibaba ang mga dumarating |
| `Ctrl+End` | Bumalik sa pinakabagong linya |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Ang susunod na tab, ang nauna |
| `Alt+1`...`Alt+9` | Ang tab na may ganoong numero |
| `Ctrl+W` | Isara ang tab: iniiwan ang channel, kinakalimutan ang pribadong usapan; sa status, isinasara ang window |

Tinatandaan ng bawat tab ang kalahating naitipa rito. Nasa *IRC* menu ng window ang *Sumali...*, *Buksan ang usapan...*,
*Nick...*, *Wala*, *Listahan ng channel*, ang mga tab, *Pribadong usapan* at *Whois ng nick* para sa nick sa ilalim ng cursor ng
listahan, *Kumonekta muli*, *Diskonekta* at *Isara*; ang `Enter` sa isang nick sa listahan ay nagbubukas ng pribadong usapan
kasama niya. Ang pagsara ng nakakonektang window ay nagtatanong muna, saka umaalis sa network kasama ang mensahe sa pag-quit.

Ang linyang hindi nagsisimula sa `/` ay sinasabi sa tab. Ang mga utos na ito ay sa client mismo; ang iba pa ay ipinapadala sa
server gaya ng pagkakatipa (ang `/knock #channel` ay `KNOCK #channel`), at sinasabi ng `//text` ang teksto, kasama ang slash.

| Utos | Ano ang ginagawa nito |
|---|---|
| `/join #channel [key]` | Sumali sa channel (puwedeng alisin ang `#`); ilan nang sabay gamit ang kuwit |
| `/part [#channel] [reason]` | Umalis sa channel |
| `/msg nick text`, `/query nick [text]` | Magsabi nang pribado; binubuksan ng `/query` ang tab nito |
| `/me text` | Isang aksyon: *\* me kumakaway* |
| `/notice target text`, `/ctcp nick command` | Isang notice, isang CTCP query (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Palitan ang nick |
| `/topic [text]` | Ipakita o itakda ang topic ng channel |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Kick, ban (ginagawang `nick!*@*` ang nick), pareho |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Ibigay o bawiin ang `@` at `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Mga mode; isang imbitasyon |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Sino ang isang tao; sino ang nasa channel; ang mga channel ng server |
| `/away [text]`, `/back` | Wala na may mensahe, at bumalik |
| `/dcc send nick [file]`, `/dcc chat nick` | Isang file na ipinadala, isang chat na inalok (tingnan ang *DCC* sa ibaba) |
| `/clear`, `/close` | Alisan ng laman ang tab (dito, hindi ang log nito); isara ito |
| `/quit [reason]` | Umalis sa network; nananatili ang window |
| `/raw line` | Ipadala ang linya sa server nang ganoon mismo |

Ang bold at mga kulay na ipinadala ng iba ay ipinapakita gaya ng pagpapakita ng mIRC (pinapatay sila ng setting na *Ipakita ang
kulay ng mIRC*). Para ipadala ang mga ito, itipa ang `%B` para sa bold, `%C` at isang numero ng kulay para sa kulay (`%C4red`),
`%I` italic, `%U` underline, `%R` reverse, `%O` para tapusin ang lahat, at `%%` para sa porsiyento: ang `Ctrl+B` at `Ctrl+K`
ay sariling key ng Navigator.

Ang linyang bumabanggit sa nick, o sa isa sa *Mga salitang highlight*, ay isang highlight: ipinipinta ito nang ganoon,
minamarkahan ang tab nito, tumutunog ang bell ng terminal, at habang wala sa harap ang terminal, may abiso sa desktop na
nagsasabi nito. Binibilang ding highlight ang pribadong mensahe.

## Mga network

Inililista ng *Mga network...* ang mga nakatagong network, sa `networks.toml` sa data directory ng plugin
(`~/.local/share/navigator/plugin-data/irc/`). Nagbubukas ng isang network ang *Idagdag...* at *I-edit...*:

- *Server*: sinusubukan nang sunud-sunod, may kuwit sa pagitan, isinusulat gaya ng tinatanggap ng *Kumonekta...*.
- *Nick* at *Alternatibong nick*: ang nick na ginagamit, at ang mga sinusubukan kapag kinuha na ito (saka ang nick na may
  idinagdag na `_`). Kapag walang laman, ang nick ay mula sa setting na *Nick*.
- *User name*, *Tunay na pangalan*: ang ipinapakita ng `WHOIS`.
- *SASL*: pag-log in sa mga serbisyo ng network bago sumali sa anuman -- *PLAIN* gamit ang *Account* (kung wala, ang nick) at
  ang password nito, o *EXTERNAL* gamit ang *Certificate* ng client (isang PEM file kasama ang key nito, na iniaabot din ng TLS).
- Ang *Password ng server*, *Password ng SASL* at *Password ng NickServ*: nakatago sa keyring ng desktop, hindi kailanman sa file.
  Kung walang keyring, walang itinatago, at itinatanong ang mga password ng SASL at NickServ kapag kumokonekta sa network.
- *Awtomatikong sumali*: ang mga channel na sinasalihan pagkakonekta, may kuwit sa pagitan; `#channel key` para sa may key.
- *Mga utos*: itinitipa pagkakonekta, bago sumali: `/mode me +x; /msg HostServ ON`, may `;` sa pagitan.
- *Magpakilala sa NickServ*: ipinapadala ang `IDENTIFY` sa NickServ pagkakonekta, para sa network na walang SASL.
- *Kumonekta sa pagsisimula*: kinokonektahan kapag nagsimula ang Navigator (kapag naka-on ang setting na *Kumonekta sa
  pagsisimula*).

Ang koneksyong naputol ay ginagawa muli, pagkatapos ng paghihintay na humahaba bawat beses, at muling sinasalihan ang mga channel
na nasalihan. Ang server na tahimik nang dalawang minuto ay tinatanong kung naroon pa; tahimik pa nang dalawang minuto, iniiwan
ito at kinokonektahan muli. Lumalabas ang ipinapadala ayon sa bilis ng server, kaya hindi itinuturing na flooding ang mahabang
paste.

Itinatago ng *Mga opsyon > I-save ang desktop* ang window ng bawat network at ang mga tab nito: ang pag-load ng desktop ay
kumokonekta muli at sumasali muli sa mga channel.

## Mga log

Isinusulat ang mga linya ng bawat tab sa `logs/NETWORK/TAB/YYYY-MM-DD.log` sa data directory ng plugin, bilang plain text na
isang linya bawat isa -- `12:00:05 <ada> morning all` -- na naipapakita ng `F3`. Kapag binuksan muli ang tab, binabasa muli
mula sa mga log nito ang mga huling linya, sa itaas ng linyang *Mga linya mula sa log*. Pinapatay ng *I-log ang bawat tab* ang
mga log.

## DCC

Nagpapadala ang DCC ng mga file, at ng chat, nang direkta sa pagitan ng dalawang client, nang walang server.

- Ang inalok na file ay itinatanong, kasama ang pangalan at laki nito. Kapag tinanggap, napupunta ito sa *Direktoryo ng
  download* -- kung wala, sa download directory ng desktop, kung wala pa rin, sa `downloads` sa data directory ng plugin --, sa
  ibang pangalan kapag may ganoong file na; kapag may mas maikling file na ganoon ang pangalan, hinihingi ang natitira nito.
- Ang `/dcc send nick file`, o ang *Ipadala sa IRC DCC...* sa isang file sa right-click menu ng panel, ay nag-aalok ng file;
  ang `/dcc send nick` lamang ay nagtatanong kung alin, na unang inaalok ang file sa ilalim ng cursor ng panel.
- Ang `/dcc chat nick`, o isang inalok at tinanggap na chat, ay nagbubukas ng tab na `=nick`, kung saan ang itinitipa ay
  diretsong napupunta sa kanila.
- Inililista ng *Mga transfer* ang bawat transfer: natanggap (`<-`) o ipinadala (`->`), gaano na karami, gaano kabilis, o paano
  natapos. Kinakansela ng `Del` ang nasa ilalim ng cursor.

Kapag nasa likod ng router, kailangang maabot ng kabilang client ang client na ito: itakda ang *Mga port ng DCC* (`5000-5010`)
at i-forward ang mga ito sa computer na ito, at ang *Address ng DCC* sa address na nakikita ng labas.

## Mga Setting

Nasa *Mga opsyon > Mga Setting > IRC client* ang default na *Nick* at *Tunay na pangalan*, ang *Mensahe sa pag-quit*, ang
*Mga salitang highlight* (may kuwit sa pagitan), kung paano ipinapakita ang oras ng bawat linya (*Oras na ipinapakita*, gaya ng
`%H:%M`; walang laman para wala), ilang linya ang itinatago ng bawat tab, at ang mga switch: *Ipakita ang kulay ng mIRC*,
*Bell sa highlight*, *Abisuhan sa highlight*, *I-log ang bawat tab* at *Kumonekta sa pagsisimula*; at ang *Direktoryo ng
download*, *Mga port ng DCC* at *Address ng DCC* ng DCC.
