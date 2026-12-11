# IRC-biðlari

![Gluggi IRC-nets: flipi fyrir stöðu þess, hverja rás og hvert einkaspjall, línur rásar með meðlimum hennar við hliðina, og línan sem skrifað er í](shots/irc-channel.svg)

IRC-biðlarinn talar IRC eins og mIRC gerir: gluggi fyrir hvert net, með flipa fyrir stöðu netsins og einum fyrir
hverja rás og hvert einkaspjall. Meðlimir rásar eru taldir upp við hlið lína hennar, og það sem skrifað er í línuna
neðst er sagt í flipanum sem sýndur er, eða framkvæmt þegar það er `/command`. *Tól > Viðbætur > IRC-biðlari*
inniheldur:

| Færsla | Hvað hún gerir |
|---|---|
| *Tengjast...* | Vistað net, eða þjónn sleginn inn (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) ásamt gælunafninu sem nota skal |
| *Net...* | Vistuðu netin: þjónar þeirra, gælunöfn, lykilorð og rásirnar sem þau ganga í |
| *Flutningar* | Skrárnar sem teknar voru við og sendar með DCC, hve langt hver er komin eða hvernig hún endaði |

Net sem þegar er opið er fært fram í stað þess að vera opnað aftur. Þjóni sem sleginn er inn án gáttar er náð með TLS á
6697; `+` á undan gátt biður um TLS á henni, og 6697 og 7000 hafa það alltaf.

## IRC-glugginn

Fliparnir eru á efstu línunni: staða netsins fyrst, síðan rásirnar og einkaspjöllin í þeirri röð sem þau opnuðust.
Flipi með einhverju nýju í er merktur; rás sem biðlarinn er ekki lengur í er sýnd innan hornklofa. Línan undir
flipunum er umræðuefni rásarinnar, eða þjónninn og töf hans í stöðunni.

| Lykill | Hvað hann gerir |
|---|---|
| `Enter` | Segir það sem skrifað er, eða framkvæmir `/command` |
| `Up`, `Down` | Það sem áður var skrifað í þennan flipa |
| `Tab` | Klárar orðið á undan bendlinum: gælunafn (þeir sem töluðu síðast fyrst; í upphafi línu fylgt af `: `), `#channel` eða `/command`. `Tab` aftur býður það næsta |
| `PgUp`, `PgDn` | Flettir línunum; þegar flett er upp er það sem berst talið neðst til hægri |
| `Ctrl+End` | Aftur að nýjustu línunni |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Næsti flipi, sá á undan |
| `Alt+1`...`Alt+9` | Flipinn með því númeri |
| `Ctrl+W` | Lokar flipanum: rás er yfirgefin, einkaspjalli gleymt; í stöðunni er glugganum lokað |

Hver flipi heldur því sem var hálfskrifað í hann. Valmynd gluggans *IRC* hefur *Ganga í rás...*, *Opna
einkaspjall...*, *Gælunafn...*, *Fjarverandi*, *Rásalisti*, flipana, *Spjalla við gælunafn* og *Whois gælunafn* fyrir
gælunafnið undir bendli listans, *Tengjast aftur*, *Aftengja* og *Loka*; `Enter` á gælunafni í listanum opnar
einkaspjall við viðkomandi. Að loka tengdum glugga spyr fyrst og yfirgefur síðan netið með kveðjuskilaboðunum.

Lína sem byrjar ekki á `/` er sögð í flipann. Þessar skipanir eru biðlarans eigin; hver önnur er send þjóninum eins og
hún er skrifuð (`/knock #channel` er `KNOCK #channel`), og `//text` segir textann, skástrikið með.

| Skipun | Hvað hún gerir |
|---|---|
| `/join #channel [key]` | Gengur í rás (`#` má sleppa); nokkrar með kommum |
| `/part [#channel] [reason]` | Yfirgefur rásina |
| `/msg nick text`, `/query nick [text]` | Segir eitthvað í einrúmi; `/query` opnar flipa þess |
| `/me text` | Athöfn: *\* me veifar* |
| `/notice target text`, `/ctcp nick command` | Tilkynning, CTCP-fyrirspurn (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Skiptir um gælunafn |
| `/topic [text]` | Sýnir eða setur umræðuefni rásarinnar |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Sparkar, bannar (gælunafni er breytt í `nick!*@*`), hvort tveggja |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Gefur eða tekur `@` og `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Hamir; boð |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Hver einhver er; hverjir eru í rás; rásir þjónsins |
| `/away [text]`, `/back` | Fjarverandi með skilaboðum, og kominn aftur |
| `/dcc send nick [file]`, `/dcc chat nick` | Sendir skrá, býður spjall (sjá *DCC* hér á eftir) |
| `/clear`, `/close` | Tæmir flipann (hér, ekki annál hans); lokar honum |
| `/quit [reason]` | Yfirgefur netið; glugginn verður eftir |
| `/raw line` | Sendir línu til þjónsins eins og hún er |

Feitletrun og litir sem aðrir senda eru sýndir eins og mIRC sýnir þá (stillingin *Sýna mIRC-liti* slekkur á þeim). Til
að senda þá skrifið þið `%B` fyrir feitletrun, `%C` og litanúmer fyrir lit (`%C4red`), `%I` skáletur, `%U`
undirstrikun, `%R` umsnúið, `%O` til að ljúka þeim öllum, og `%%` fyrir prósentumerki: `Ctrl+B` og `Ctrl+K` eru
eigin lyklar Navigator.

Lína sem nefnir gælunafnið, eða eitthvert af *Merkingarorð*, er merking: hún er lituð þannig, flipi hennar merktur,
bjalla skjáhermisins hringir, og meðan skjáhermirinn er ekki í forgrunni segir tilkynning skjáborðsins frá henni.
Einkaskilaboð teljast merking.

## Net

*Net...* telur upp vistuðu netin, í `networks.toml` í gagnamöppu viðbótarinnar
(`~/.local/share/navigator/plugin-data/irc/`). *Bæta við...* og *Breyta...* opna eitt net:

- *Þjónar*: reyndir hver á eftir öðrum, komma á milli, skrifaðir eins og *Tengjast...* tekur við þeim.
- *Gælunafn* og *Varagælunöfn*: gælunafnið sem tekið er, og þau sem reynd eru þegar það er upptekið (síðan
  gælunafnið með `_` bætt við). Sé það autt er gælunafnið úr stillingunni *Gælunafn*.
- *Notandanafn*, *Rétt nafn*: það sem `WHOIS` sýnir.
- *SASL*: innskráning í þjónustur netsins áður en gengið er í nokkuð -- *PLAIN* með *Aðgangur* (annars gælunafninu)
  og lykilorði hans, eða *EXTERNAL* með *Skilríki* biðlarans (PEM-skrá með lykli sínum, sem TLS framvísar líka).
- *Lykilorð þjóns*, *SASL-lykilorð* og *NickServ-lykilorð*: geymd í lyklakippu skjáborðsins, aldrei í skránni. Án
  lyklakippu er ekkert geymt, og spurt er um SASL- og NickServ-lykilorðin þegar tengst er netinu.
- *Ganga sjálfkrafa í*: rásirnar sem gengið er í eftir tengingu, komma á milli; `#channel key` fyrir rás með lykli.
- *Skipanir*: skrifaðar eftir tengingu, áður en gengið er í rásir: `/mode me +x; /msg HostServ ON`, `;` á milli.
- *Auðkenna hjá NickServ*: `IDENTIFY` sent til NickServ eftir tengingu, fyrir net án SASL.
- *Tengjast við ræsingu*: tengst þegar Navigator ræsist (með stillinguna *Tengjast við ræsingu* á).

Tenging sem rofnar er gerð aftur, eftir bið sem lengist í hvert sinn, og gengið er aftur í rásirnar sem gengið hafði
verið í. Þjónn sem hefur þagað í tvær mínútur er spurður hvort hann sé þar; þegi hann tvær mínútur í viðbót er hann
yfirgefinn og tengst honum aftur. Það sem sent er fer út á hraða þjónsins, svo löng líming er ekki tekin sem flóð.

*Valkostir > Vista skjáborð* geymir glugga hvers nets og flipa hans: þegar skjáborðið er hlaðið er tengst aftur og
gengið aftur í rásirnar.

## Annálar

Línur hvers flipa eru skrifaðar í `logs/NETWORK/TAB/YYYY-MM-DD.log` í gagnamöppu viðbótarinnar, sem hreinn texti,
ein lína í einu -- `12:00:05 <ada> morning all` --, sem `F3` sýnir. Þegar flipi opnast aftur eru síðustu línur hans
lesnar aftur úr annálum hans, fyrir ofan línuna *Línur úr annálnum*. *Skrá hvern flipa* slekkur á annálunum.

## DCC

DCC sendir skrár, og spjall, beint á milli tveggja biðlara, án þjónsins.

- Spurt er um skrá sem boðin er, með nafni hennar og stærð. Sé hún samþykkt fer hún í *Niðurhalsmappa* -- annars
  niðurhalsmöppu skjáborðsins, annars `downloads` í gagnamöppu viðbótarinnar --, undir öðru nafni þegar skrá með
  því nafni er þar fyrir; sé styttri skrá með því nafni þar er beðið um afganginn af henni.
- `/dcc send nick file`, eða *Senda með IRC DCC...* í hægrismellivalmynd skráar í spjaldi, býður skrá;
  `/dcc send nick` eitt og sér spyr hverja, og býður fyrst skrána undir bendli spjaldsins.
- `/dcc chat nick`, eða spjall sem boðið er og samþykkt, opnar flipa sem heitir `=nick`, þar sem það sem skrifað er
  fer beint til hins.
- *Flutningar* telur upp hvern flutning: móttekinn (`<-`) eða sendan (`->`), hve mikið af honum, hve hratt, eða
  hvernig hann endaði. `Del` hættir við þann sem er undir bendlinum.

Á bak við beini þarf hinn biðlarinn að ná til þessa: stillið *DCC-gáttir* (`5000-5010`) og áframsendið þær til
þessarar tölvu, og *DCC-vistfang* á vistfangið sem umheimurinn sér.

## Stillingar

*Valkostir > Stillingar > IRC-biðlari* hefur sjálfgefið *Gælunafn* og *Rétt nafn*, *Kveðjuskilaboð*,
*Merkingarorð* (komma á milli), hvernig tími hverrar línu er sýndur (*Tímasnið*, eins og `%H:%M`; autt fyrir engan),
hve margar línur hver flipi geymir, og rofana: *Sýna mIRC-liti*, *Bjalla við merkingu*, *Tilkynna við merkingu*,
*Skrá hvern flipa* og *Tengjast við ræsingu*; og fyrir DCC *Niðurhalsmappa*, *DCC-gáttir* og *DCC-vistfang*.
