# Klienti IRC

![Dritarja e një rrjeti IRC: një skedë për gjendjen e tij, për çdo kanal dhe çdo bisedë private, rreshtat e një kanali me anëtarët e tij anash dhe rreshti ku shkruhet](shots/irc-channel.svg)

Klienti IRC flet në IRC ashtu si mIRC: një dritare për çdo rrjet, me një skedë për gjendjen e rrjetit dhe nga një për
çdo kanal dhe çdo bisedë private (një *query*). Anëtarët e një kanali renditen pranë rreshtave të tij, dhe ajo që
shkruhet në rreshtin poshtë thuhet në skedën e shfaqur, ose kryhet kur është një `/command`. *Mjetet > Shtojcat >
Klienti IRC* ka:

| Zëri | Çfarë bën |
|---|---|
| *Lidhu...* | Një rrjet i ruajtur, ose një server i shkruar (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) me nofkën që do të marrë |
| *Rrjetet...* | Rrjetet e ruajtura: serverët, nofkat, fjalëkalimet dhe kanalet ku hyjnë |
| *Transferimet* | Skedarët e marrë dhe të dërguar me DCC, sa ka ecur secili ose si përfundoi |

Një rrjet tashmë i hapur sillet përpara në vend që të hapet sërish. Një server i shkruar pa portë arrihet me TLS në
6697; `+` para një porte kërkon TLS në të, ndërsa 6697 dhe 7000 e kanë gjithmonë.

## Dritarja IRC

Skedat janë në rreshtin e sipërm: së pari gjendja e rrjetit, pastaj kanalet dhe bisedat private sipas radhës kur u
hapën. Një skedë me diçka të re në të shënohet; një kanal ku klienti nuk është më shfaqet në kllapa. Rreshti nën
skeda është tema e kanalit, ose në gjendje serveri dhe vonesa e tij.

| Tasti | Çfarë bën |
|---|---|
| `Enter` | Thotë atë që u shkrua, ose kryen `/command` |
| `Up`, `Down` | Çfarë u shkrua më parë në këtë skedë |
| `Tab` | Plotëson fjalën para kursorit: një nofkë (së pari ata që folën të fundit; në fillim të rreshtit ndiqet nga `: `), një `#channel` ose një `/command`. `Tab` sërish ofron tjetrën |
| `PgUp`, `PgDn` | Lëviz rreshtat; kur janë lëvizur lart, ajo që vjen numërohet poshtë djathtas |
| `Ctrl+End` | Kthehu te rreshti më i ri |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Skeda tjetër, ajo e mëparshme |
| `Alt+1`...`Alt+9` | Skeda me atë numër |
| `Ctrl+W` | Mbyll skedën: kanali lihet, biseda private harrohet; në gjendje, mbyllet dritarja |

Çdo skedë mban atë që u shkrua përgjysmë në të. Menyja *IRC* e dritares ka *Hyr...*, *Hap bisedë...*, *Nofka...*,
*Larg*, *Lista e kanaleve*, skedat, *Bisedë private* dhe *Whois nofka* për nofkën nën kursorin e listës, *Rilidhu*,
*Shkëputu* dhe *Mbyll*; `Enter` mbi një nofkë në listë hap një bisedë private me të. Mbyllja e një dritareje të
lidhur pyet së pari, pastaj e lë rrjetin me mesazhin e daljes.

Një rresht që nuk fillon me `/` i thuhet skedës. Këto komanda janë të vetë klientit; çdo tjetër i dërgohet serverit
ashtu si u shkrua (`/knock #channel` është `KNOCK #channel`), dhe `//text` thotë tekstin, bashkë me vijën e pjerrët.

| Komanda | Çfarë bën |
|---|---|
| `/join #channel [key]` | Hyr në një kanal (`#` mund të mungojë); disa me presje |
| `/part [#channel] [reason]` | Lë kanalin |
| `/msg nick text`, `/query nick [text]` | Thuaj diçka privatisht; `/query` hap skedën e saj |
| `/me text` | Një veprim: *\* me përshëndet me dorë* |
| `/notice target text`, `/ctcp nick command` | Një njoftim, një pyetje CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Ndrysho nofkën |
| `/topic [text]` | Shfaq ose cakto temën e kanalit |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Përjashto, ndalo (nofka bëhet `nick!*@*`), të dyja |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Jep ose hiq `@` dhe `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Mënyrat; një ftesë |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kush është dikush; kush është në një kanal; kanalet e serverit |
| `/away [text]`, `/back` | Larg me një mesazh, dhe kthim |
| `/dcc send nick [file]`, `/dcc chat nick` | Një skedar i dërguar, një bisedë e ofruar (shih *DCC* më poshtë) |
| `/clear`, `/close` | Zbraz skedën (këtu, jo regjistrin e saj); mbylle |
| `/quit [reason]` | Lë rrjetin; dritarja mbetet |
| `/raw line` | Dërgo një rresht te serveri ashtu siç është |

Shkronjat e trasha dhe ngjyrat e dërguara nga të tjerët shfaqen ashtu si i shfaq mIRC (cilësimi *Shfaq ngjyrat
mIRC* i çaktivizon). Për t'i dërguar, shkruani `%B` për të trasha, `%C` dhe një numër ngjyre për ngjyrë (`%C4red`),
`%I` të pjerrëta, `%U` të nënvizuara, `%R` të përmbysura, `%O` për t'i mbyllur të gjitha dhe `%%` për shenjën e
përqindjes: `Ctrl+B` dhe `Ctrl+K` janë taste të vetë Navigator-it.

Një rresht që përmend nofkën, ose një nga *Fjalët e theksuara*, është theksim: ngjyroset si i tillë, skeda e tij
shënohet, zilja e terminalit bie, dhe për sa kohë terminali nuk është përpara, një njoftim i desktopit e thotë. Një
mesazh privat llogaritet si theksim.

## Rrjetet

*Rrjetet...* rendit rrjetet e ruajtura, në `networks.toml` në dosjen e të dhënave të shtojcës
(`~/.local/share/navigator/plugin-data/irc/`). *Shto...* dhe *Redakto...* hapin një rrjet:

- *Serverët*: provohen me radhë, me presje mes tyre, të shkruar ashtu si i merr *Lidhu...*.
- *Nofka* dhe *Nofka alternative*: nofka që merret dhe ato që provohen kur ajo është e zënë (pastaj nofka me `_` të
  shtuar). E lënë bosh, nofka është ajo e cilësimit *Nofka*.
- *Emri i përdoruesit*, *Emri i vërtetë*: çfarë tregon `WHOIS`.
- *SASL*: hyrja në shërbimet e rrjetit para se të hyjë kudo -- *PLAIN* me *Llogaria* (përndryshe nofkën) dhe
  fjalëkalimin e saj, ose *EXTERNAL* me *Certifikata* e klientit (një skedar PEM me çelësin e tij, që e paraqet edhe
  TLS).
- Fjalëkalimet e *Serverit*, *SASL* dhe *NickServ*: ruhen në mbajtësen e çelësave të desktopit, kurrë në skedar. Pa
  mbajtëse çelësash nuk ruhet asgjë, dhe fjalëkalimet SASL dhe NickServ kërkohen kur lidhet me rrjetin.
- *Hyrje automatike*: kanalet ku hyn pasi lidhet, me presje mes tyre; `#channel key` për një me çelës.
- *Komandat*: shkruhen pasi lidhet, para hyrjes: `/mode me +x; /msg HostServ ON`, me `;` mes tyre.
- *Identifikohu te NickServ*: `IDENTIFY` i dërgohet NickServ pasi lidhet, për një rrjet pa SASL.
- *Lidhu në nisje*: lidhet kur nis Navigator (me cilësimin *Lidhu në nisje* aktiv).

Një lidhje që bie bëhet sërish, pas një pritjeje që rritet çdo herë, dhe hyhet sërish në kanalet ku ishte. Një
server i heshtur për dy minuta pyetet nëse është aty; i heshtur edhe dy minuta, lihet dhe lidhja bëhet sërish. Çfarë
dërgohet del me ritmin e serverit, kështu që një ngjitje e gjatë nuk merret për vërshim (flood).

*Opsione > Ruaj desktopin* mban dritaren e çdo rrjeti dhe skedat e saj: ngarkimi i desktopit lidhet sërish dhe hyn
sërish në kanale.

## Regjistrat

Rreshtat e çdo skede shkruhen në `logs/NETWORK/TAB/YYYY-MM-DD.log` në dosjen e të dhënave të shtojcës, si tekst i
thjeshtë, nga një rresht -- `12:00:05 <ada> morning all` --, që `F3` e shfaq. Kur një skedë hapet sërish, rreshtat e
saj të fundit lexohen nga regjistrat, mbi një rresht *Rreshta nga regjistri*. *Regjistro çdo skedë* i çaktivizon
regjistrat.

## DCC

DCC dërgon skedarë, dhe biseda, drejtpërdrejt mes dy klientëve, pa serverin.

- Për një skedar të ofruar pyetet, me emrin dhe madhësinë e tij. I pranuar, shkon në *Dosja e shkarkimeve* --
  përndryshe në dosjen e shkarkimeve të desktopit, përndryshe në `downloads` në dosjen e të dhënave të shtojcës --,
  me një emër të vetin kur aty ka tashmë një të tillë; kur aty ka një skedar më të shkurtër me atë emër, kërkohet
  pjesa tjetër e tij.
- `/dcc send nick file`, ose *Dërgo me IRC DCC...* mbi një skedar në menynë e klikimit të djathtë të një paneli, ofron
  një skedar; `/dcc send nick` vetëm pyet cilin, duke ofruar së pari skedarin nën kursorin e panelit.
- `/dcc chat nick`, ose një bisedë e ofruar dhe e pranuar, hap një skedë të quajtur `=nick`, ku ajo që shkruhet shkon
  drejt te tjetri.
- *Transferimet* rendit çdo transferim: të marrë (`<-`) ose të dërguar (`->`), sa prej tij, sa shpejt, ose si
  përfundoi. `Del` anulon atë nën kursor.

Pas një ruteri, klienti tjetër duhet ta arrijë këtë: caktoni *Portat DCC* (`5000-5010`) dhe përcillini ato te ky
kompjuter, dhe *Adresa DCC* në adresën që shihet nga jashtë.

## Cilësimet

*Opsione > Cilësimet > Klienti IRC* ka *Nofka* dhe *Emri i vërtetë* të paracaktuar, *Mesazhi i daljes*, *Fjalët e
theksuara* (me presje mes tyre), si shfaqet ora e çdo rreshti (*Ora shfaqet si*, si `%H:%M`; bosh për asnjë), sa
rreshta mban çdo skedë, dhe çelësat: *Shfaq ngjyrat mIRC*, *Zile në theksim*, *Njofto në theksim*, *Regjistro çdo
skedë* dhe *Lidhu në nisje*; si dhe për DCC *Dosja e shkarkimeve*, *Portat DCC* dhe *Adresa DCC*.
