# Klîentê IRC

![Paceya toreke IRC: rûpelek ji bo rewşa torê, ji bo her kanalê û her axaftina taybet, rêzên kanalekê bi endamên wê li kêlekê, û rêza ku tê de tê nivîsandin](shots/irc-channel.svg)

Klîentê IRC li ser IRC wek mIRC diaxive: ji bo her torê paceyek, bi rûpelekê ji bo rewşa torê û yekê ji bo her kanalê
û her axaftina taybet (*query*). Endamên kanalê li kêleka rêzên wê têne rêzkirin, û ya ku di rêza jêrîn de tê
nivîsandin di rûpela xuyayî de tê gotin, an jî gava `/command` be tê pêkanîn. Di *Amûr > Pêvek > Klîentê IRC* de ev hene:

| Tomar | Çi dike |
|---|---|
| *Girê bide...* | Toreke tomarkirî, an pêşkêşkarek ku tê nivîsandin (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) bi nasnavê ku were girtin |
| *Tor...* | Torên tomarkirî: pêşkêşkar, nasnav, şîfre û kanalên ku ew tevlî dibin |
| *Veguhastin* | Pelên ku bi DCC hatine wergirtin û şandin, her yek heta ku derê çûye an çawa qediyaye |

Toreke ku jixwe vekirî ye tê pêş, li şûna ku dîsa were vekirin. Pêşkêşkarek ku bê port hatiye nivîsandin bi TLS li ser
6697 tê girêdan; `+` li ber portekê TLS li ser wê dixwaze, û 6697 û 7000 her tim TLS hene.

## Paceya IRC

Rûpel li rêza jorîn in: pêşî rewşa torê, paşê kanal û axaftinên taybet bi rêza ku vebûne. Rûpela ku tiştekî nû tê de
hebe tê nîşankirin; kanala ku klîent êdî ne tê de ye di nav kevanan de tê nîşandan. Rêza di bin rûpelan de mijara kanalê
ye, an jî di rewşê de pêşkêşkar û derengiya wî.

| Bişkojk | Çi dike |
|---|---|
| `Enter` | Ya hatiye nivîsandin dibêje, an `/command` pêk tîne |
| `Up`, `Down` | Ya ku berê di vê rûpelê de hatiye nivîsandin |
| `Tab` | Peyva berî nîşanderê temam dike: nasnavek (yên ku herî dawî axivîne pêşî; li destpêka rêzê `: ` li pey tê), `#channel` an `/command`. `Tab` dîsa ya din pêşniyar dike |
| `PgUp`, `PgDn` | Rêzan dizivirîne; gava ber bi jor ve hatibe zivirandin, ya ku tê li jêr rastê tê hejmartin |
| `Ctrl+End` | Vedigere rêza herî nû |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Rûpela pêş, ya berê |
| `Alt+1`...`Alt+9` | Rûpela bi wê hejmarê |
| `Ctrl+W` | Rûpelê digire: ji kanalê derdikeve, axaftina taybet tê jibîrkirin; li ser rewşê, pace tê girtin |

Her rûpel ya ku nîv tê de hatiye nivîsandin diparêze. Menuya *IRC* ya paceyê *Tevlî bibe...*, *Axaftina taybet...*,
*Nasnav...*, *Ne li vir*, *Lîsteya kanalan*, rûpel, *Axaftina taybet* û *Whois a nasnavê* ji bo nasnavê di bin nîşanderê
lîsteyê de, *Dîsa girê bide*, *Qet bike* û *Bigire* digire; `Enter` li ser nasnavekî di lîsteyê de bi wî re axaftineke taybet
vedike. Girtina paceyeke girêdayî pêşî dipirse, paşê bi peyama derketinê ji torê derdikeve.

Rêza ku bi `/` dest pê nake ji rûpelê re tê gotin. Ev ferman yên klîent bi xwe ne; her fermaneke din wek ku hatiye nivîsandin
ji pêşkêşkar re tê şandin (`/knock #channel` dibe `KNOCK #channel`), û `//text` nivîsê, bi xêza xwar û hemûyî, dibêje.

| Ferman | Çi dike |
|---|---|
| `/join #channel [key]` | Tevlî kanalekê dibe (`#` dikare were avêtin); çend kanal bi bêhnokan |
| `/part [#channel] [reason]` | Ji kanalê derdikeve |
| `/msg nick text`, `/query nick [text]` | Tiştekî bi taybetî dibêje; `/query` rûpela wê vedike |
| `/me text` | Çalakiyek: *\* me dest dihejîne* |
| `/notice target text`, `/ctcp nick command` | Notice, pirsa CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Nasnavê diguherîne |
| `/topic [text]` | Mijara kanalê nîşan dide an saz dike |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Derxistin, qedexekirin (nasnav dibe `nick!*@*`), herdu |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | `@` û `+` dide an distîne |
| `/mode [target] modes`, `/invite nick [#channel]` | Mod; vexwendinek |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kesek kî ye; kî di kanalê de ye; kanalên pêşkêşkar |
| `/away [text]`, `/back` | Ne li vir bi peyamekê, û vegera |
| `/dcc send nick [file]`, `/dcc chat nick` | Pelek tê şandin, sohbetek tê pêşniyarkirin (li jêr *DCC* binêre) |
| `/clear`, `/close` | Rûpelê vala dike (li vir, ne tomara wê); wê digire |
| `/quit [reason]` | Ji torê derdikeve; pace dimîne |
| `/raw line` | Rêzekê wek xwe ji pêşkêşkar re dişîne |

Nivîsa qalind û rengên ku yên din dişînin wek ku mIRC nîşan dide têne nîşandan (mîhenga *Rengên mIRC nîşan bide* wan
digire). Ji bo şandina wan, `%B` ji bo qalind, `%C` û hejmara rengekî ji bo reng (`%C4red`), `%I` ji bo xwar, `%U` ji bo
binxêz, `%R` ji bo berevajî, `%O` ji bo qedandina hemûyan, û `%%` ji bo nîşana sedî binivîse: `Ctrl+B` û `Ctrl+K`
bişkojkên Navigator bi xwe ne.

Rêza ku navê nasnavê, an yek ji *Peyvên ronîkirinê* tê de derbas dibe, ronîkirinek e: bi vî rengî tê boyaxkirin, rûpela
wê tê nîşankirin, zengila termînalê lê dide, û heta ku termînal ne li pêş be agahdariyeke sermaseyê wê dibêje. Peyameke
taybet jî wek ronîkirinê tê hesibandin.

## Tor

*Tor...* torên tomarkirî lîste dike, di `networks.toml` de di peldanka daneyên pêvekê de
(`~/.local/share/navigator/plugin-data/irc/`). *Zêde...* û *Guherîn...* torekê vedikin:

- *Pêşkêşkar*: yek li pey yekê têne ceribandin, bêhnokek di navbera wan de, wek ku *Girê bide...* wan digire têne nivîsandin.
- *Nasnav* û *Nasnavên din*: nasnavê ku tê girtin, û yên ku gava ew hatibe girtin têne ceribandin (paşê nasnav bi `_`
  zêdekirî). Ger vala bimîne, nasnav yê mîhenga *Nasnav* e.
- *Navê bikarhêner*, *Navê rastîn*: ya ku `WHOIS` nîşan dide.
- *SASL*: têketina karûbarên torê berî tevlîbûna tiştekî -- *PLAIN* bi *Hesab* (an jî nasnav) û şîfreya wî, an *EXTERNAL*
  bi *Sertîfîka* ya klîent (pelekî PEM bi kilîta wî, ku TLS jî pêşkêş dike).
- Şîfreyên *Pêşkêşkar*, *SASL* û *NickServ*: di kilîtdanka sermaseyê de têne parastin, qet ne di pelê de. Bê kilîtdank
  tiştek nayê parastin, û şîfreyên SASL û NickServ dema girêdana bi torê re têne pirsîn.
- *Xweber tevlî bibe*: kanalên ku piştî girêdanê tevlî wan tê bûn, bêhnokek di navbera wan de; `#channel key` ji bo kanaleke
  bi kilît.
- *Ferman*: piştî girêdanê, berî tevlîbûnê têne nivîsandin: `/mode me +x; /msg HostServ ON`, `;` di navbera wan de.
- *Xwe bi NickServ diyar bike*: piştî girêdanê `IDENTIFY` ji NickServ re tê şandin, ji bo toreke bê SASL.
- *Di destpêkê de girê bide*: dema Navigator dest pê dike pê ve tê girêdan (gava mîhenga *Di destpêkê de girê bide* vekirî be).

Girêdana ku diqete dîsa tê çêkirin, piştî bendemayîneke ku her car dirêjtir dibe, û dîsa tevlî kanalên ku tê de bû tê bûn.
Ji pêşkêşkarê ku du deqeyan bêdeng bimîne tê pirsîn ka ew li wir e; ger du deqeyên din jî bêdeng bimîne, jê tê derketin
û dîsa pê ve tê girêdan. Ya ku tê şandin bi leza pêşkêşkar derdikeve, ji ber vê yekê pêvekirineke dirêj wek lehîkirinê
nayê hesibandin.

*Vebijark > Sermaseyê tomar bike* paceya her torê û rûpelên wê diparêze: barkirina sermaseyê dîsa girê dide û dîsa tevlî
kanalan dibe.

## Tomar

Rêzên her rûpelê di `logs/NETWORK/TAB/YYYY-MM-DD.log` de di peldanka daneyên pêvekê de têne nivîsandin, wek nivîsa sade,
her rêzek rêzek -- `12:00:05 <ada> morning all` -- ku `F3` nîşan dide. Gava rûpelek dîsa vedibe, rêzên wê yên dawî ji
tomarên wê têne xwendin, li jora rêzeke *Rêzên ji tomarê*. *Tomara her rûpelê* tomaran digire.

## DCC

DCC pelan, û sohbetan, rasterast di navbera du klîentan de dişîne, bê pêşkêşkar.

- Li ser pelê ku tê pêşniyarkirin, bi nav û mezinahiya wî, tê pirsîn. Ger were qebûlkirin, diçe *Peldanka daxistinê* --
  an jî peldanka daxistinê ya sermaseyê, an jî `downloads` di peldanka daneyên pêvekê de --, bi navekî xwe gava pelek bi
  wî navî jixwe li wir hebe; gava pelekî kurttir bi wî navî li wir hebe, mayîna wî tê xwestin.
- `/dcc send nick file`, an *Bi IRC DCC bişîne...* li ser pelekî di menuya klîka rast a panelê de, pelekî pêşniyar dike;
  `/dcc send nick` bi tenê dipirse kîjan, û pelê di bin nîşanderê panelê de pêşî tê pêşniyarkirin.
- `/dcc chat nick`, an sohbeteke pêşniyarkirî û qebûlkirî, rûpelek bi navê `=nick` vedike, ku ya tê de tê nivîsandin
  rasterast diçe cem wan.
- *Veguhastin* her veguhastinê lîste dike: wergirtî (`<-`) an şandî (`->`), çiqas jê, bi çi lezê, an çawa qediya. `Del`
  ya di bin nîşanderê de betal dike.

Li pişt rêveberekê (router), divê klîentê din bigihîje vî klîentî: *Portên DCC* (`5000-5010`) saz bike û wan ber bi vê
komputerê ve bişîne, û *Navnîşana DCC* jî navnîşana ku ji derve tê dîtin.

## Mîheng

Di *Vebijark > Mîheng > Klîentê IRC* de *Nasnav* û *Navê rastîn* ên standard, *Peyama derketinê*, *Peyvên ronîkirinê*
(bêhnokek di navbera wan de), dema her rêzê çawa tê nîşandan (*Formata demê*, wek `%H:%M`; vala ji bo tune), her rûpel
çend rêzan diparêze, û guhêrbar hene: *Rengên mIRC nîşan bide*, *Zengil li ronîkirinê*, *Agahdarî li ronîkirinê*,
*Tomara her rûpelê* û *Di destpêkê de girê bide*; û yên DCC: *Peldanka daxistinê*, *Portên DCC* û *Navnîşana DCC*.
