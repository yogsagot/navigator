# Client IRC

![Fereastra unei rețele IRC: o filă pentru starea ei, pentru fiecare canal și fiecare discuție privată, liniile unui canal cu membrii lui alături și linia în care se scrie](shots/irc-channel.svg)

Clientul IRC vorbește pe IRC cum o face mIRC: câte o fereastră pentru fiecare rețea, cu o filă pentru starea rețelei
și câte una pentru fiecare canal și fiecare conversație privată (o *discuție privată*). Membrii unui canal sunt
afișați lângă liniile lui, iar ce se scrie în linia de jos este spus în fila afișată sau executat, când este o
`/command`. *Utilitare > Pluginuri > Client IRC* are:

| Intrare | Ce face |
|---|---|
| *Conectare...* | O rețea păstrată sau un server introdus (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`), cu pseudonimul de folosit |
| *Rețele...* | Rețelele păstrate: serverele, pseudonimele, parolele și canalele pe care intră |
| *Transferuri* | Fișierele primite și trimise prin DCC, cât a ajuns fiecare sau cum s-a încheiat |

O rețea deja deschisă este adusă în față, nu deschisă din nou. Un server introdus fără port este contactat prin TLS
pe 6697; `+` în fața unui port cere TLS pe el, iar 6697 și 7000 îl au întotdeauna.

## Fereastra IRC

Filele sunt pe linia de sus: întâi starea rețelei, apoi canalele și discuțiile private, în ordinea în care s-au
deschis. O filă în care a apărut ceva nou este marcată; un canal pe care clientul nu mai este e afișat între
paranteze. Linia de sub file este subiectul canalului sau, în fila de stare, serverul și întârzierea lui.

| Tastă | Ce face |
|---|---|
| `Enter` | Spune ce s-a scris sau execută `/command` |
| `Up`, `Down` | Ce s-a scris înainte în această filă |
| `Tab` | Completează cuvântul dinaintea cursorului: un pseudonim (întâi cei care au vorbit ultimii; la începutul liniei urmat de `: `), un `#channel` sau o `/command`. `Tab` din nou o oferă pe următoarea |
| `PgUp`, `PgDn` | Derulează liniile; când sunt derulate în sus, ce sosește e numărat în colțul din dreapta jos |
| `Ctrl+End` | Înapoi la linia cea mai nouă |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Fila următoare, cea anterioară |
| `Alt+1`...`Alt+9` | Fila cu acel număr |
| `Ctrl+W` | Închide fila: un canal este părăsit, o discuție privată uitată; în fila de stare se închide fereastra |

Fiecare filă păstrează ce s-a scris pe jumătate în ea. Meniul *IRC* al ferestrei are *Intrare...*, *Deschidere
discuție...*, *Pseudonim...*, *Absent*, *Lista canalelor*, filele, *Discuție privată* și *Whois pseudonim* pentru
pseudonimul de sub cursorul listei, *Reconectare*, *Deconectare* și *Închide*; `Enter` pe un pseudonim din listă
deschide o discuție privată cu el. Închiderea unei ferestre conectate întreabă mai întâi, apoi părăsește rețeaua cu
mesajul la ieșire.

O linie care nu începe cu `/` este spusă filei. Comenzile de mai jos sunt ale clientului; oricare alta este trimisă
serverului așa cum a fost scrisă (`/knock #channel` devine `KNOCK #channel`), iar `//text` spune textul, cu tot cu
bară.

| Comandă | Ce face |
|---|---|
| `/join #channel [key]` | Intră pe un canal (`#` poate lipsi); mai multe, cu virgule |
| `/part [#channel] [reason]` | Părăsește canalul |
| `/msg nick text`, `/query nick [text]` | Spune ceva în privat; `/query` îi deschide fila |
| `/me text` | O acțiune: *\* me face cu mâna* |
| `/notice target text`, `/ctcp nick command` | O notificare, o interogare CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Schimbă pseudonimul |
| `/topic [text]` | Afișează sau setează subiectul canalului |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Dă afară, interzice (un pseudonim devine `nick!*@*`), ambele |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Dă sau ia `@` și `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Moduri; o invitație |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Cine este cineva; cine e pe un canal; canalele serverului |
| `/away [text]`, `/back` | Absent cu un mesaj, și înapoi |
| `/dcc send nick [file]`, `/dcc chat nick` | Un fișier trimis, o discuție oferită (vezi *DCC* mai jos) |
| `/clear`, `/close` | Golește fila (aici, nu și jurnalul ei); o închide |
| `/quit [reason]` | Părăsește rețeaua; fereastra rămâne |
| `/raw line` | Trimite serverului o linie așa cum este |

Aldinele și culorile trimise de alții sunt afișate cum le afișează mIRC (setarea *Afișare culori mIRC* le
dezactivează). Pentru a le trimite, scrieți `%B` pentru aldine, `%C` și un număr de culoare pentru culoare
(`%C4red`), `%I` cursiv, `%U` subliniat, `%R` invers, `%O` pentru a le încheia pe toate și `%%` pentru semnul
procent: `Ctrl+B` și `Ctrl+K` sunt taste ale lui Navigator.

O linie care numește pseudonimul sau unul dintre *Cuvinte evidențiate* este o evidențiere: este colorată ca atare,
fila ei este marcată, terminalul sună, iar cât timp terminalul nu este în față o notificare pe desktop o anunță. Un
mesaj privat contează ca evidențiere.

## Rețele

*Rețele...* listează rețelele păstrate, în `networks.toml` din directorul de date al pluginului
(`~/.local/share/navigator/plugin-data/irc/`). *Adăugare...* și *Editare...* deschid o rețea:

- *Servere*: încercate pe rând, separate prin virgulă, scrise cum le primește *Conectare...*.
- *Pseudonim* și *Pseudonime alternative*: pseudonimul folosit și cele încercate când e ocupat (apoi pseudonimul cu
  `_` adăugat). Lăsat gol, pseudonimul este cel din setarea *Pseudonim*.
- *Nume utilizator*, *Nume real*: ce arată `WHOIS`.
- *SASL*: autentificarea la serviciile rețelei înainte de a intra undeva -- *PLAIN* cu *Cont* (altfel pseudonimul) și
  parola lui, sau *EXTERNAL* cu *Certificat* de client (un fișier PEM cu cheia lui, pe care îl prezintă și TLS).
- Parolele *Server*, *SASL* și *NickServ*: păstrate în portcheiul desktopului, niciodată în fișier. Fără portchei nu
  se păstrează nimic, iar parolele SASL și NickServ sunt cerute la conectarea la rețea.
- *Intrare automată*: canalele pe care se intră după conectare, separate prin virgulă; `#channel key` pentru unul cu
  cheie.
- *Comenzi*: scrise după conectare, înainte de intrarea pe canale: `/mode me +x; /msg HostServ ON`, separate prin
  `;`.
- *Identificare la NickServ*: `IDENTIFY` trimis lui NickServ după conectare, pentru o rețea fără SASL.
- *Conectare la pornire*: conectare când pornește Navigator (cu setarea *Conectare la start* activă).

O conexiune care cade este refăcută, după o așteptare care crește de fiecare dată, iar pe canalele pe care se
intrase se intră din nou. Un server tăcut două minute este întrebat dacă mai e acolo; tăcut încă două minute, este
părăsit și conectarea se reface. Ce se trimite pleacă în ritmul serverului, astfel încât o lipire lungă nu e luată
drept inundare.

*Opțiuni > Salvare desktop* păstrează fereastra fiecărei rețele și filele ei: încărcarea desktopului se conectează din
nou și intră din nou pe canale.

## Jurnale

Liniile fiecărei file sunt scrise în `logs/NETWORK/TAB/YYYY-MM-DD.log` din directorul de date al pluginului, ca text
simplu, câte o linie -- `12:00:05 <ada> morning all` --, pe care `F3` îl afișează. Când o filă se deschide din nou,
ultimele ei linii sunt citite înapoi din jurnale, deasupra unei linii *Linii din jurnal*. *Jurnal pentru fiecare
filă* dezactivează jurnalele.

## DCC

DCC trimite fișiere, și discuții, direct între doi clienți, fără server.

- Pentru un fișier oferit se întreabă, cu numele și mărimea lui. Acceptat, ajunge în *Director de descărcare* --
  altfel în directorul de descărcări al desktopului, altfel în `downloads` din directorul de date al pluginului --,
  sub un nume propriu când există deja unul la fel; când acolo e un fișier mai scurt cu acel nume, se cere restul
  lui.
- `/dcc send nick file` sau *Trimitere prin IRC DCC...* pe un fișier, în meniul de clic dreapta al unui panou,
  oferă un fișier; `/dcc send nick` singur întreabă care, oferind întâi fișierul de sub cursorul panoului.
- `/dcc chat nick`, sau o discuție oferită și acceptată, deschide o filă numită `=nick`, în care ce se scrie ajunge
  direct la celălalt.
- *Transferuri* listează fiecare transfer: primit (`<-`) sau trimis (`->`), cât din el, cât de repede sau cum s-a
  încheiat. `Del` îl anulează pe cel de sub cursor.

În spatele unui router, celălalt client trebuie să ajungă la acesta: setați *Porturi DCC* (`5000-5010`) și
redirecționați-le către acest calculator, iar *Adresă DCC* la adresa pe care o vede exteriorul.

## Setări

*Opțiuni > Setări > Client IRC* are *Pseudonim* și *Nume real* implicite, *Mesaj la ieșire*, *Cuvinte evidențiate*
(separate prin virgulă), cum e afișată ora fiecărei linii (*Formatul orei*, ca `%H:%M`; gol pentru deloc), câte
linii păstrează fiecare filă și comutatoarele: *Afișare culori mIRC*, *Bip la evidențiere*, *Notificare la
evidențiere*, *Jurnal pentru fiecare filă* și *Conectare la start*; plus, pentru DCC, *Director de descărcare*,
*Porturi DCC* și *Adresă DCC*.
